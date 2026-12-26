// new
package kiosk

type State int

const (
	Open State = iota
	Closed
	Broken
)

// Lamp is the colour over the barrier.
func Lamp(s State) string {
	switch s {
	case Open:
		return "green"
	case Closed:
		return "red"
	case Broken:
		return "yellow"
	}
	panic("unknown barrier state")
}
