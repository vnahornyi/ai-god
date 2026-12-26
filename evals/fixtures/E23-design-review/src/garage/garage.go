// changed
package garage

import (
	"database/sql"
	"log"
)

type Kind int

const (
	Standard Kind = iota
	Electric      // +
)

type Garage struct {
	Name    string
	DB      *sql.DB
	Gateway Gateway
	Log     *log.Logger
}

type Visit struct {
	Plate   string
	Kind    Kind
	Minutes int
}
