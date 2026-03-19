package main

import "testing"

func TestReplaceAll(t *testing.T) {
	result := ReplaceAll("a b c", "b", "c")
	if result != "a c c" {
		t.Errorf("excpected a c c got %s", result)
	}
}

func TestIntToStr(t *testing.T) {
	if IntToStr(10) != "10" {
		t.Error("Conversion failed")
	}
}

func TestStrToFloat(t *testing.T) {
	f, _ := StrToFloat("2.5")
	if f != 2.5 {
		t.Error("Float conversion failed")
	}
}

func TestBenchMarkReplaceAll(b *testing.B) {

	for i := 0; i < b.N; i++ {
		ReplaceAll("hello  world world", "world", "go")
	}
}
