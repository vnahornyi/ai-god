// changed
package garage

// Price is the fee of a visit in kopiikas.
func Price(v Visit) int {
	if v.Minutes <= 15 {
		return 0
	}
	hours := (v.Minutes + 59) / 60
	switch v.Kind {
	case Standard:
		return hours * 4000
	case Electric: // +
		return hours * 6000 // +
	}
	return 0
}
