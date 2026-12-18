package main

import (
	"github.com/yuin/gopher-lua" //some random repo doing 99% of the work for me
)

func main() {
	L := lua.NewState()
	defer L.Close()
	if err := L.DoFile("../script.lua"); err != nil { //change path 
		panic(err)
	}
}