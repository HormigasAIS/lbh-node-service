package main

import (
	"path/filepath"
	"os"
	"log"
    "bufio"
    "bytes"
    "crypto/hmac"
    "crypto/sha256"
    "encoding/hex"
    "fmt"
    "net"
    "net/http"
    "strings"
)

func cargarClaveColonia() string {
	if k := strings.TrimSpace(os.Getenv("LBH_SECRET_KEY")); k != "" {
		return k
	}
	ruta := os.Getenv("LBH_SECRET_FILE")
	if ruta == "" {
		home, err := os.UserHomeDir()
		if err != nil || home == "" {
			log.Fatal("no se pudo determinar HOME para cargar la clave LBH")
		}
		ruta = filepath.Join(home, ".lbh", "secret.key")
	}
	data, err := os.ReadFile(ruta)
	if err != nil {
		log.Fatalf("no se pudo leer clave LBH desde %s: %v", ruta, err)
	}
	clave := strings.TrimSpace(string(data))
	if clave == "" {
		log.Fatalf("clave LBH vacia en %s", ruta)
	}
	return clave
} 

func clavesHMACActivas() []string {
    var claves []string
    seen := map[string]struct{}{}
    add := func(k string) {
        k = strings.TrimSpace(k)
        if k == "" {
            return
        }
        if _, ok := seen[k]; !ok {
            seen[k] = struct{}{}
            claves = append(claves, k)
        }
    }
    add(os.Getenv("LBH_HMAC_KEY"))
    add(os.Getenv("LBH_TG_HMAC_KEY"))
    add(cargarClaveColonia())
    return claves
}

func validarFirma(mensaje, firmaHex string) bool {
    firmaLimpia := strings.TrimSpace(strings.TrimPrefix(strings.TrimSpace(firmaHex), "SIG:"))
    if firmaLimpia == "" {
        return false
    }
    for _, clave := range clavesHMACActivas() {
        h := hmac.New(sha256.New, []byte(clave))
        h.Write([]byte(mensaje))
        expectedFirma := hex.EncodeToString(h.Sum(nil))
        if hmac.Equal([]byte(expectedFirma), []byte(firmaLimpia)) {
            return true
        }
    }
    return false
}

func handleCentinela(conn net.Conn) {
    defer conn.Close()
    scanner := bufio.NewScanner(conn)
    for scanner.Scan() {
        raw := scanner.Text()
        parts := strings.Split(raw, "|")
        if len(parts) == 3 {
            mensaje := parts[0] + "|" + parts[1]
            if validarFirma(mensaje, parts[2]) {
                fmt.Printf("🛡️ Firma validada para %s\n", parts[0])
                jsonPayload := fmt.Sprintf(`{"nodo":"CENTINELA_V24","payload":"%s","firma":"%s"}`, parts[0], parts[2])
                resp, err := http.Post("http://localhost:8100/feromona", "application/json", bytes.NewBuffer([]byte(jsonPayload)))
                if err == nil {
                    resp.Body.Close()
                    fmt.Printf("✅ Feromona retransmitida: %s\n", parts[0])
                }
            } else {
                fmt.Println("❌ ALERTA: Firma inválida detectada.")
            }
        }
    }
}

func main() {
    ln, err := net.Listen("tcp", ":9001")
    if err != nil {
        panic(err)
    }
    fmt.Println("📡 Bridge Centinela (Seguridad HMAC) activo en :9001...")
    for {
        conn, err := ln.Accept()
        if err != nil { continue }
        go handleCentinela(conn)
    }
}
