package main

import (
	"fmt"
	"io/ioutil"
	"os"
	"path/filepath"
)

var includeExtensions = map[string]bool{
	".go":   true,
	".py":   true,
	".js":   true,
	".ts":   true,
	".java": true,
	".c":    true,
	".cpp":  true,
	".h":    true,
	".hpp":  true,
	".rs":   true,
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Please provide a directory to scan.")
		os.Exit(1)
	}
	rootDir := os.Args[1]

	err := filepath.Walk(rootDir, func(path string, info os.FileInfo, err error) error {
		if err != nil {
			return err
		}
		if !info.IsDir() && includeExtensions[filepath.Ext(path)] {
			content, err := ioutil.ReadFile(path)
			if err != nil {
				return err
			}
			
			fmt.Printf("%s\n\n", string(content))
		}
		return nil
	})

	if err != nil {
		fmt.Printf("An error occurred: %v\n", err)
	}
}