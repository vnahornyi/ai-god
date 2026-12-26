// base
package garage

// Gateway takes the money for a visit. A nil error means the money was taken; any error means it was not.
type Gateway interface {
	Charge(plate string, amount int) error
}
