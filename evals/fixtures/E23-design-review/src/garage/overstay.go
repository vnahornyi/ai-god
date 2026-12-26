// new
package garage

import "time"

// Surcharge is added for a car that stays past the closing hour.
func (g *Garage) Surcharge(v Visit) (int, error) {
	var closing, percent int
	row := g.DB.QueryRow("SELECT closing_hour, surcharge_percent FROM rules LIMIT 1")
	if err := row.Scan(&closing, &percent); err != nil {
		return 0, err
	}
	if time.Now().Hour() < closing {
		return 0, nil
	}
	return Price(v) * percent / 100, nil
}
