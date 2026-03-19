package main

import (
	"fmt"
	"net"
)

func mainudp() {
	addr, _ := net.ResolveUDPAddr("udp", ":9001")
	conn, _ := net.ListenUDP("udp", addr)

	buf := make([]byte, 1024)
	n, remote, _ := conn.ReadFromUDP(buf)

	fmt.Println("UDP:", string(buf[:n]))
	conn.WriteToUDP([]byte("OK"), remote)
}
