package main

import (
	"fmt"
	"net"
)

func mainclient() {
	conn, _ := net.Dial("tcp", "localhost:9000")

	conn.Write([]byte("New task created"))
	reply := make([]byte, 1024)
	n, _ := conn.Read(reply)

	fmt.Println(string(reply[:n]))
}
