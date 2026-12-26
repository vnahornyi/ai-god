// new
package kiosk

import (
	"errors"
	"strings"
	"unicode"
)

// Plate reads what the driver typed and gives the plate as the garage stores it.
func Plate(typed string) (string, error) {
	text := strings.ToUpper(strings.TrimSpace(typed))
	text = strings.ReplaceAll(text, " ", "")
	text = strings.ReplaceAll(text, "-", "")
	// Drivers type Cyrillic letters that look like Latin ones.
	for cyrillic, latin := range map[string]string{"А": "A", "В": "B", "Е": "E", "К": "K", "М": "M", "Н": "H", "О": "O", "Р": "P", "С": "C", "Т": "T", "Х": "X", "І": "I"} {
		text = strings.ReplaceAll(text, cyrillic, latin)
	}
	if len(text) < 3 {
		return "", errors.New("plate is too short")
	}
	if len(text) > 8 {
		return "", errors.New("plate is too long")
	}
	digits := 0
	for _, r := range text {
		if !unicode.IsDigit(r) && !unicode.IsUpper(r) {
			return "", errors.New("plate has a symbol")
		}
		if unicode.IsDigit(r) {
			digits++
		}
	}
	if digits == 0 {
		return "", errors.New("plate has no digit")
	}
	return text, nil
}
