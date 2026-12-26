// changed
package garage

import (
	"fmt"
	"strings"
)

// Export writes the month for the accountants.
func Export(date string, visits []Visit) string {
	var b strings.Builder
	for _, v := range visits {
		hours := (v.Minutes + 59) / 60 // +
		fee := hours * 4000            // +
		if v.Kind == Electric {        // +
			fee = hours * 6000 // +
		} // +
		if v.Minutes <= 15 { // +
			fee = 0 // +
		} // +
		fmt.Fprintf(&b, "%s;%s;%d;%d\n", date, v.Plate, fee, fee/6)
	}
	return b.String()
}
