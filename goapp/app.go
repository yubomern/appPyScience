package main

import (
	"fmt"
	"strconv"
	"strings"
)

func ReplaceAll(str, old, new string) string {
	return strings.ReplaceAll(str, old, new)

}

func IntToStr(n int) string {
	return strconv.Itoa(n)
}
func StrToFloat(s string) (float64, error) {
	return strconv.ParseFloat(s, 64)
}

func main() {
	text := "hello world world"
	fmt.Println(ReplaceAll(text, "world", "golang"))

	fmt.Println(IntToStr(123))

	f, _ := StrToFloat("3.14")
	fmt.Println(f)
}
