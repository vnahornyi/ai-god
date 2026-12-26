// new
package kiosk

import (
	"fmt"

	"example.com/park/garage"
)

// Receipt is the text the kiosk prints.
func Receipt(g *garage.Garage, v garage.Visit) string {
	return fmt.Sprintf("%s\n%s %s\n%d", g.Name, garage.Label(v.Kind), v.Plate, garage.Price(v))
}
