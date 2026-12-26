// new
package garage

// Offline is used while the card terminal cannot be reached.
type Offline struct{ pending []string }

func (o *Offline) Charge(plate string, amount int) error {
	o.pending = append(o.pending, plate)
	return nil
}
