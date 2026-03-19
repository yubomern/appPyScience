package main

import (
	"fmt"
	"net"
)

func mainserver() {
	ln, _ := net.Listen("tcp", ":9000")
	fmt.Println("TCP Server running...")

	for {
		conn, _ := ln.Accept()
		go handle(conn)
	}
}

func handle(conn net.Conn) {
	defer conn.Close()
	buf := make([]byte, 1024)
	n, _ := conn.Read(buf)

	fmt.Println("Received:", string(buf[:n]))
	conn.Write([]byte("Notification received"))
}
