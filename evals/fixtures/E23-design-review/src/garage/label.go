// changed
package garage

// Label is the line of the receipt that names the tariff.
func Label(k Kind) string {
	switch k {
	case Standard:
		return "Parking"
	case Electric: // +
		return "Parking with charging" // +
	}
	return ""
}
