# 2. PS CPM Portfolio (Condition and Performance Management)

- **Docupedia Hauptseite (Root):** `https://inside-docupedia.bosch.com/confluence/x/W4J7w`
- **Verantwortlicher Stream:** STREAM Condition and Performance Management & Leadership Routines (CPM&LR)
- **Zielsetzung:** Bereitstellung standardisierter End-to-End-Lösungen für Shopfloor-Prozesse in PS-Werken in enger Zusammenarbeit mit dem RB Table CPM und dem Fusion Team CPM (BMLP & TOM).

---

## 2.1 IAS Core / CPM Core Solutions & Modules

Die Kernlösungen basieren primär auf **Nexeed IAS** (bereitgestellt durch BD / ehemals BCI) und bilden das Rückgrat für Shopfloor Management, Reporting und Abweichungsmanagement:

### DDLR (Digital Daily Leadership Routines)
- **Kategorie:** IAS Core (`IAS DDLR` / `DDLR 2.0`)
- **Provider:** BD (Ex-BCI)
- **Phase:** Roll-Out
- **Beschreibung:** Umfassende Standardlösung in Nexeed IAS zur digitalen Durchführung der täglichen Führungsroutinen auf dem Shopfloor (Morning Meetings, Schichtübergaben, Kommunikationskaskaden über Linien- und Bereichsebenen hinweg inkl. Maßnahmenverfolgung).

### DDLRlite (+ IAS Dashboarding)
- **Kategorie:** IAS Core (`IAS DDLRlite + DB`)
- **Provider:** BD (Ex-BCI)
- **Phase:** Roll-Out
- **Beschreibung:** Leichtgewichtige Variante von DDLR in Kombination mit Nexeed IAS Dashboarding. Dient insbesondere als strategischer Nachfolger zur **Ablösung von ActiveCockpit (AC)** und ermöglicht das Arbeiten mit Spaces, Dashboards, Widgets und Routinen bei geringerem Einführungsaufwand.

### Weitere IAS Core & CPM Kernmodule
- **IAS SFMe (Shopfloor Management Essentials):** Basismodul für Shopfloor Management (Provider: BD, Phase: Roll-Out).
- **IAS Deviation Management (DEVI):** Standardmodul zur systematischen Erfassung, Eskalation, Ursachenanalyse und Maßnahmenverfolgung bei Abweichungen (Provider: BD, Phase: Roll-Out).
- **IAS GPO (Global Production Overview):** Globale Produktionsübersicht und Datenbereitstellung z. B. via Data Publisher / MAP Data as a Service (Provider: BD, Phase: Running).
- **GPR (Global Performance Reporting):** Standardisiertes KPI-Reporting (z. B. OEE, FPY/FTY, PC, POT, Pareto-Verlustanalysen über Linien, Werke und IPNs hinweg; Provider: BD, Phase: Running).
- **MES – IPN Management View (IPN MV) & GPM (Global Performance Management):** Übergreifende Performance- und Netzwerksteuerung.
- **ADE (Anomaly Detection Engine):** KI-gestützte Erkennung von Prozessanomalien.

---

## 2.2 DDLRlite Extensions (Add-Ons zu SFM Solutions)

Spezifische Erweiterungen und Brücken-Services, die das Arbeiten mit DDLRlite und den SFM-Lösungen in den PS-Werken automatisieren:

| Extension / Add-On | Provider | Phase | Funktion & Nutzen |
|---|---|---|---|
| **Task Bridge** | PS/BDO | Pilot | IAS Ticket Synchronization Service – synchronisiert Aufgaben/Tickets zwischen Shopfloor-Systemen. |
| **AutoInsert Job** | PS/BDO | Development | Automatisierte Job-/Datenanlage für Shopfloor-Routinen. |
| **Downtime Bridge** | PS/BDO | Development | MES $\rightarrow$ IAS Interruption Synchronization Service (automatische Synchronisation von Stillständen). |
| **Q/S Events** | SFM Community / WG SFM | Roll-Out | Integration und Visualisierung von Qualitäts- und Sicherheitsereignissen im Shopfloor Management. |
| **PDCA Report** | SFM Community / WG SFM | Planned | Strukturierte PDCA-Berichterstattung für kontinuierliche Verbesserung. |
| **Kiosk Mode** | SFM Community / WG SFM | Roll-Out | Optimierte Anzeige- und Bedienoberfläche für Shopfloor-Terminals/Großbildschirme an der Linie. |

---

## 2.3 CPM Solution Extensions (Übergreifende Erweiterungen)

Erweiterungen für das gesamte CPM-Portfolio zur Steigerung von Automatisierung, KI-Unterstützung und Flexibilität:

| Solution Extension | Provider | Phase | Funktion & Nutzen |
|---|---|---|---|
| **MMA** | BD | Piloting | Erweiterung im CPM-Lösungsumfeld. |
| **RICO (Risk Companion)** | WG SFM | POC | KI-basierter Risk- / LernWerk-Agent im Bereich AgenticAI@SFM. |
| **Agent Suite** | WG SFM | POC | KI-Agenten-Suite zur Unterstützung der Shopfloor-Management-Prozesse. |
| **Widget Builder** | BCI-CN | Roll-Out | Ermöglicht die flexible Erstellung eigener Widgets für IAS Dashboards (u. a. PoCs in CaP, NaP). |
| **Workflow Builder** | BCI-CN | POC | Werkzeug zur Modellierung und Automatisierung von Shopfloor-Workflows. |
