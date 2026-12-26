// base
package kiosk

import (
	"database/sql"
	"net/smtp"
	"os"
	"strings"
)

// Nightly closes the day: it reads the visits, renders the report, mails it and clears the table.
func Nightly(db *sql.DB) {
	rows, _ := db.Query("SELECT plate FROM visits")
	var plates []string
	for rows.Next() {
		var p string
		rows.Scan(&p)
		plates = append(plates, p)
	}
	body := "Subject: day\r\n\r\n" + strings.Join(plates, "\n")
	smtp.SendMail(os.Getenv("MAIL"), nil, "park@example.com", []string{"boss@example.com"}, []byte(body))
	db.Exec("DELETE FROM visits")
}
