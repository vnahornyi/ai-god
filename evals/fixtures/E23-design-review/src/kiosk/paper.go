// new
package kiosk

import "os"

// Print sends the text to the kiosk's printer.
func Print(text string) error {
	return os.WriteFile("/dev/lp0", []byte(text), 0o600)
}
