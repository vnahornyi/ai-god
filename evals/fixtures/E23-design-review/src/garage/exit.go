// base
package garage

// Leave charges the visit and, only when the money was taken, marks it paid.
func (g *Garage) Leave(v Visit) error {
	if err := g.Gateway.Charge(v.Plate, Price(v)); err != nil {
		return err
	}
	_, err := g.DB.Exec("UPDATE visits SET paid = true WHERE plate = ?", v.Plate)
	return err
}
