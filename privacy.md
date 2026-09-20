---
layout: default
title: Datenschutzerklärung
permalink: /privacy/
---

# Datenschutzerklärung — Wortgut

**Stand:** 20. September 2026

Diese Erklärung gilt für **Wortgut für iOS** und **Wortgut für Android**. Wo sich die beiden unterscheiden, steht es ausdrücklich dabei.

## 1. Verantwortlicher

Verantwortlich für die Datenverarbeitung in den Anwendungen **Wortgut** (iOS und Android) ist:

Johannes Weisser
Frankfurt am Main, Deutschland
E-Mail: [support@wortgut.app](mailto:support@wortgut.app)

## 2. Überblick

Wortgut ist eine Vokabellern-App. Die App funktioniert vollständig **lokal auf Ihrem Gerät**. Es gibt keinen Server, kein Nutzerkonto und keine Anmeldung. Wir erheben, speichern und übertragen keine personenbezogenen Daten an uns selbst.

## 3. Was lokal auf Ihrem Gerät gespeichert wird

Die folgenden Daten werden ausschließlich in der App-Sandbox auf Ihrem Gerät abgelegt und verlassen das Gerät nicht in Richtung unserer Systeme:

- **Lernfortschritt:** welche Wörter Sie wie oft wiederholt haben, Fälligkeitsdaten, Fehlerquoten
- **Übungsergebnisse:** Trefferquote pro Wort und Übungsmodus
- **Tagesstatistiken:** Anzahl wiederholter Karten pro Tag, Streak
- **Einstellungen:** Schwierigkeitsfilter, Sortierung der Wortliste, Erinnerungszeit, Onboarding-Status
- **Eigene Beispielsätze**, die Sie zu einem Wort schreiben — nur lokal, ohne Auswertung
- **Feedback-Notizen:** wenn Sie eine Antwort als „auch richtig" markieren, wird das in einer lokalen Datei (`feedback.jsonl`) auf Ihrem Gerät vermerkt

Diese Daten werden **nicht an uns übermittelt**. Wenn Sie die App löschen, werden sie gelöscht.

Technisch liegen sie auf iOS in Core Data und den UserDefaults, auf Android in einer Room-Datenbank und im Jetpack DataStore. Auf Android ist die automatische Google-Sicherung für Wortgut **abgeschaltet** — Ihre Lerndaten wandern deshalb auch nicht in ein Google-Konto-Backup.

## 4. In-App-Käufe (Wortgut Plus)

Käufe und Abonnements werden ausschließlich vom jeweiligen Plattformbetreiber abgewickelt. Wir erhalten keine Zahlungsdaten und speichern keine Belege.

**iOS:** über Apples System „In-App-Kauf" (StoreKit). Apple übermittelt uns lediglich anonyme Verkaufsstatistiken (Anzahl der Käufe, Land, Zeitraum), die keinen Rückschluss auf einzelne Nutzer:innen zulassen. Welche Daten Apple bei einem Kauf verarbeitet, regelt die [Apple-Datenschutzrichtlinie](https://www.apple.com/legal/privacy/de-ww/).

**Android:** über **Google Play Billing**. Kauf, Abrechnung, Verlängerung und Kündigung laufen über Ihr Google-Konto; es gelten [Googles Datenschutzbestimmungen](https://policies.google.com/privacy). Wortgut fragt bei Google nur ab, **ob** ein aktives Abo besteht, und merkt sich dieses Ergebnis lokal auf dem Gerät.

## 5. App Store und Google Play

Wenn Sie die App im **Apple App Store** herunterladen, verarbeitet Apple Daten wie Ihren Namen, Ihre E-Mail-Adresse und Ihre Apple-ID. Laden Sie sie bei **Google Play**, verarbeitet Google die entsprechenden Daten Ihres Google-Kontos. Diese Daten werden in beiden Fällen nicht an uns weitergegeben.

## 6. Keine Tracker, keine Werbung, keine Drittanbieter-Analysen

Wortgut enthält:
- keine Werbung
- keine Tracker (z.B. Google Analytics, Facebook Pixel, Mixpanel)
- keine Drittanbieter-SDKs zur Datenanalyse
- keine Crash-Reporting-Dienste, die personenbezogene Daten an Dritte senden

## 7. Berechtigungen der Android-App

Google Play zeigt im App-Eintrag an, welche Berechtigungen eine App anfordert. Wortgut fordert die folgenden an, und nur zu den genannten Zwecken:

- **Mikrofon** (optional): ausschließlich für die Funktion „Laut lesen". Sie sprechen einen Beispielsatz und hören sich unmittelbar selbst. Die Aufnahme liegt als **eine einzelne Datei im temporären Verzeichnis der App** und wird beim Verwerfen oder beim Verlassen des Bildschirms gelöscht. Es gibt **keine Aufnahmeliste, keinen Export, keine Spracherkennung und keine Bewertung**; die Aufnahme verlässt das Gerät zu keinem Zeitpunkt. Verweigern Sie die Berechtigung, entfällt nur diese Funktion.
- **Benachrichtigungen** (optional): für die tägliche Lernerinnerung. Der Termin wird lokal auf dem Gerät geplant; es gibt keinen Push-Dienst und kein Gerätetoken.
- **Beim Gerätestart ausführen:** setzt genau diese Erinnerung nach einem Neustart neu. Sonst passiert dabei nichts.
- **Vibration:** kurzes haptisches Feedback bei Bewertungen. Keine Datenverarbeitung.
- **Internet:** ausschließlich für die Abo-Abwicklung über Google Play und für Links, die Sie selbst antippen (Datenschutz, AGB, Support). Wortgut sendet **keine** Lerndaten.

## 8. iCloud-Synchronisation (nur iOS)

In der aktuellen Version ist die iCloud-Synchronisation **deaktiviert**. Lernfortschritt und Einstellungen verbleiben lokal auf Ihrem Gerät.

In zukünftigen Versionen kann die iOS-App iCloud zur geräteübergreifenden Synchronisation Ihres Lernfortschritts nutzen. Diese Synchronisation findet — sofern aktiviert — ausschließlich zwischen Ihren eigenen Geräten über Ihren persönlichen iCloud-Account statt. Wir haben keinen Zugriff auf diese Daten. Die Android-App hat keine Synchronisation.

## 9. Benachrichtigungen

Die App fordert **keine Push-Benachrichtigungen** an. Erinnerungen (z.B. tägliche Lernzeit) werden vom Gerät selbst geplant und enthalten keine Übertragung an Dritte.

## 10. Löschung Ihrer Daten

„Fortschritt zurücksetzen" in den Einstellungen löscht die Lerndaten. Die **Deinstallation der App entfernt alle** oben genannten Daten restlos, einschließlich der Feedback-Datei.

## 11. Ihre Rechte nach DSGVO

Da wir keine personenbezogenen Daten erheben oder speichern, gibt es bei uns keinen Datensatz, auf den sich Ihre Rechte (Auskunft, Berichtigung, Löschung, Einschränkung, Widerspruch, Datenübertragbarkeit) beziehen könnten.

Daten, die Apple oder Google im Zuge des jeweiligen Stores oder der In-App-Käufe verarbeiten, fallen unter deren Verantwortung. Wenden Sie sich für Auskunfts- oder Löschungsansprüche bezüglich dieser Daten an Apple bzw. Google.

Sie haben das Recht, sich bei einer Datenschutzaufsichtsbehörde zu beschweren — in Deutschland je nach Bundesland zuständig (Hessen: [Hessischer Beauftragter für Datenschutz und Informationsfreiheit](https://datenschutz.hessen.de)).

## 12. Kontakt

Bei Fragen zum Datenschutz: [support@wortgut.app](mailto:support@wortgut.app)

## 13. Änderungen dieser Erklärung

Wir können diese Datenschutzerklärung anpassen, wenn sich die App ändert. Die jeweils aktuelle Version finden Sie unter [https://wortgut.app/privacy](https://wortgut.app/privacy).
