# 3. CPM Processes (Miro Boards: Shopfloor Management & Deviation Management)

- **Datenquelle:** Interne Miro Boards des Streams CPM&LR (synchronisiert via n8n-Workflow oder Miro REST API Skript `scripts/fetch_miro_processes.py`).
- **Fokus:** Standardisierte Level-3-End-to-End-Prozesse (Haupt- und Nebenprozesse) als Basis für die Lösungsentwicklung auf dem Shopfloor.

---

## 3.1 Shopfloor Management (SFM) Processes

Verantwortliche Arbeitsgruppe: **Working Group Shopfloor Management (WG SFM)**

### Konfiguration & Setup
1. **Initial setup of DMM line level configuration:** Erstkonfiguration des Daily Management Meetings (DMM) auf Linienebene.
2. **Initial setup of DMM area level configuration:** Erstkonfiguration des Daily Management Meetings (DMM) auf Bereichsebene.

### Schichtübergabe (Shift Handover)
3. **Prepare Shift Handover:** Vorbereitung der Schichtübergabe anhand aktueller Schicht-KPIs, Ereignisse und offener Punkte.
4. **Execute Shift Handover Face to Face:** Durchführung der persönlichen Schichtübergabe direkt an der Linie/Station.
5. **Execute Shift Handover Not Face to Face:** Durchführung der zeitversetzten/digitalen Schichtübergabe über das System (ohne direktes Aufeinandertreffen der Schichten).

### Regelkommunikation & Eskalation (Daily Morning Meetings & Reviews)
6. **Prepare Daily Morning Meeting on Line Level:** Vorbereitung der täglichen Kurzbesprechung auf Linienebene.
7. **Execute Daily Morning Meeting on Line Level:** Durchführung des Daily Morning Meetings auf Linienebene (KPI-Check, Abweichungen, Maßnahmen).
8. **Prepare Daily Morning Meeting on Area Level:** Vorbereitung der Regelkommunikation auf Bereichsebene (inkl. eskalierter Themen aus den Linien).
9. **Execute Daily Morning Meeting on Area Level:** Durchführung des Daily Morning Meetings auf Bereichsebene.
10. **Prepare Product Performance Review:** Vorbereitung des produktbezogenen Performance-Reviews.
11. **Execute Product Performance Review:** Durchführung des Product Performance Reviews.

---

## 3.2 Deviation Management (DEVI) Processes

Verantwortliche Arbeitsgruppe: **Working Group Deviation Management (WG DEVI)**

### System-Setup & Regeldefinition
1. **Set Up System to detect deviations based on conditions over time and time series data:** Systemkonfiguration zur Erkennung von Abweichungen auf Basis von Zustands- und Zeitreihendaten.
2. **Setup the system to react on deviations:** Einrichtung der Reaktions-, Alarmierungs- und Eskalationslogik bei erkannten Abweichungen.
3. **Improve existing rule for deviation detection and response:** Kontinuierliche Anpassung und Schärfung bestehender Erkennungs- und Reaktionsregeln.

### Erkennung & Reaktion (Detection & Response)
4. **Execute deviation detection on condition over time and time series data:** Laufende Überwachung und Erkennung von Abweichungen in Prozess- und Maschinendaten.
5. **Execute deviation response on condition over time and time series data:** Initiale Reaktion, Dokumentation und Klassifizierung nach Eintritt einer Abweichung.

### Maßnahmenausführung (Corrective & Preventive Actions)
6. **Execute reactive action by the responsible person to work according to standard:** Durchführung einer reaktiven Sofort-/Korrekturmaßnahme durch den Verantwortlichen gemäß definiertem Standard.
7. **Execute preventive action based on predefined standard:** Durchführung einer vorbeugenden Maßnahme nach vordefiniertem Standard.
8. **Execute (reactive & preventive) action by MAE:** Durchführung reaktiver und präventiver Maßnahmen an Maschinen und Anlagen (MAE / Instandhaltung).
9. **Execute reactive action without predefined standard:** Durchführung einer reaktiven Maßnahme, wenn noch kein Standard existiert (inkl. strukturierter Problemlösung / Root Cause Analysis).
10. **Execute preventive action without predefined standard:** Ableitung und Durchführung neuer präventiver Maßnahmen ohne bisherigen Standard.

---

## 3.3 Automatisch synchronisierte Miro-Frames (Platzhalter für n8n / API-Output)

*(Unterhalb dieses Abschnitts hängt das Skript `scripts/fetch_miro_processes.py` bzw. dein n8n-Workflow die direkt aus den Miro-Frames extrahierten Sticky Notes und Prozessschritte an.)*
