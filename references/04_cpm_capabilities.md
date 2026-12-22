# 4. CPM Capabilities (Enterprise Architecture Capability Map)

- **Docupedia Hauptseite (Root):** `https://inside-docupedia.bosch.com/confluence/x/OwOLdgE`
- **Titel:** Steer and decide data driven | Manage Conditions and Performance (V1.0)
- **Umfang:** 6 Level-1 Capabilities (`CAP.M2S.010` bis `CAP.M2S.060`), unterteilt in Level 2 und Level 3.

# Capability Map: Steer and decide data driven | Manage Conditions and Performance

**Version:** V1.0  
**Domäne:** Condition and Performance Management (CPM / M2S / BMLP)  
**Struktur:** Level 1 (Haupt-Capabilities) → Level 2 (Fähigkeitsgruppen) → Level 3 (Spezifische Fähigkeiten)

---

# CAP.M2S.010 – Data Acquisition and Contextualization (L1)

- **Capability Identifier:** `CAP.M2S.010`
- **Level:** L1
- **Capability Level 1:** Data Acquisition and Contextualization
- **Leitmotiv / Rolle:** Foundation – We obtain the data
- **Description (short):** Capturing, validating, and enriching production and process data with operational context to create a reliable data foundation.
- **Description (detailed):** Encompasses the systematic collection of raw data from diverse sources (PLCs, sensors, manual inputs) and its subsequent enrichment with contextual information (e.g., product ID, order number, machine, personnel). This is the prerequisite for any data-driven analysis and AI application within the BMLP environment.
- **Description (German):** Umfasst die systematische Sammlung von Rohdaten aus verschiedenen Quellen (SPSen, Sensoren, manuelle Eingaben) und deren anschließende Anreicherung mit Kontextinformationen (z.B. Produkt-ID, Auftragsnummer, Maschine, Personal). Dies ist die Voraussetzung für jede datengetriebene Analyse und KI-Anwendung in der BMLP-Umgebung.

---

## CAP.M2S.010.010 – Production Data Acquisition (L2)

- **Capability Identifier:** `CAP.M2S.010.010`
- **Level:** L2
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Data Acquisition
- **Description (short):** Systematically collecting process, machine, and quality data from the shop floor.
- **Description (detailed):** Focuses on the technical connection and collection of data from sources like PLCs, SCADA, sensors, and manual input stations. Defines what data is collected, at what frequency, and in what format.
- **Description (German):** Konzentriert sich auf die technische Verbindung und Sammlung von Daten aus Quellen wie SPSen, SCADA, Sensoren und manuellen Eingabestationen. Definiert, welche Daten gesammelt werden, in welcher Frequenz und in welchem Format.

### CAP.M2S.010.010.010 – Collect Production Data (L3)

- **Capability Identifier:** `CAP.M2S.010.010.010`
- **Level:** L3
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Data Acquisition (`CAP.M2S.010.010`)
- **Capability Level 3:** Collect Production Data
- **Description (short):** Automatically and manually capturing raw data from equipment, processes, and systems.
- **Description (detailed):** Implements the technical collection of time-series data (e.g., pressures, temperatures), event data (e.g., faults), and count values (e.g., good/scrap parts) from defined shop floor sources.
- **Description (German):** Implementiert die technische Sammlung von Zeitreihendaten (z.B. Drücke, Temperaturen), Ereignisdaten (z.B. Störungen) und Zählwerten (z.B. Gut-/Schlechtteile) aus definierten Shopfloor-Quellen.

### CAP.M2S.010.010.020 – Contextualize Data (L3)

- **Capability Identifier:** `CAP.M2S.010.010.020`
- **Level:** L3
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Data Acquisition (`CAP.M2S.010.010`)
- **Capability Level 3:** Contextualize Data
- **Description (short):** Enriching raw data with metadata and operational context (e.g., product, order, equipment, timestamp).
- **Description (detailed):** Automatically links collected raw data with relevant context from MES and ERP systems. Example: A pressure value is linked to the producing machine, the current production order, the material batch, and the operator to enable causal analysis.
- **Description (German):** Verknüpft automatisch gesammelte Rohdaten mit relevantem Kontext aus MES- und ERP-Systemen. Beispiel: Ein Druckwert wird mit der produzierenden Maschine, dem aktuellen Produktionsauftrag, der Materialcharge und dem Bediener verknüpft, um Kausalanalysen zu ermöglichen.

### CAP.M2S.010.010.030 – Manage Data Definitions (L3)

- **Capability Identifier:** `CAP.M2S.010.010.030`
- **Level:** L3
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Data Acquisition (`CAP.M2S.010.010`)
- **Capability Level 3:** Manage Data Definitions
- **Description (short):** Centrally managing and standardizing data definitions, metadata, and data models.
- **Description (detailed):** Ensures that all systems and stakeholders have a common understanding of critical data elements (e.g., definition of 'downtime', 'cycle time'). This capability is the foundation for enterprise-wide KPI benchmarking and vendor collaboration.
- **Description (German):** Stellt sicher, dass alle Systeme und Beteiligten ein gemeinsames Verständnis kritischer Datenelemente haben (z.B. Definition von 'Stillstandszeit', 'Zykluszeit'). Diese Fähigkeit ist die Grundlage für unternehmensweites KPI-Benchmarking und Lieferantenzusammenarbeit.

---

## CAP.M2S.010.020 – Production Master Data Management (L2)

- **Capability Identifier:** `CAP.M2S.010.020`
- **Level:** L2
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Master Data Management
- **Description (short):** Managing master data required for the planning, execution, and analysis of production.
- **Description (detailed):** Includes the maintenance of master data such as shift models, asset hierarchies, personnel qualifications, and material masters. Ensures a correct and up-to-date data basis for operational processes.
- **Description (German):** Umfasst die Pflege von Stammdaten wie Schichtmodellen, Anlagenhierarchien, Personalqualifikationen und Materialstämmen. Stellt eine korrekte und aktuelle Datenbasis für operative Prozesse sicher.

### CAP.M2S.010.020.010 – Manage Shop Floor Structure (L3)

- **Capability Identifier:** `CAP.M2S.010.020.010`
- **Level:** L3
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Master Data Management (`CAP.M2S.010.020`)
- **Capability Level 3:** Manage Shop Floor Structure
- **Description (short):** Maintaining master data of the physical and logical plant structure (lines, workstations, buffers).
- **Description (detailed):** Defines and maintains the hierarchy of production areas, lines, stations, and machines in the system. This forms the basis for the correct assignment of data and KPIs.
- **Description (German):** Definiert und pflegt die Hierarchie von Produktionsbereichen, Linien, Stationen und Maschinen im System. Dies bildet die Basis für die korrekte Zuordnung von Daten und KPIs.

### CAP.M2S.010.020.020 – Manage Organizational Data (L3)

- **Capability Identifier:** `CAP.M2S.010.020.020`
- **Level:** L3
- **Capability Level 1:** Data Acquisition and Contextualization (`CAP.M2S.010`)
- **Capability Level 2:** Production Master Data Management (`CAP.M2S.010.020`)
- **Capability Level 3:** Manage Organizational Data
- **Description (short):** Maintaining master data of the production organization (e.g., personnel, shift schedules).
- **Description (detailed):** Manages organizational master data such as shift models, staff schedules, and qualification matrices, which are necessary for production control and performance analysis.
- **Description (German):** Verwaltet organisatorische Stammdaten wie Schichtmodelle, Personalpläne und Qualifikationsmatrizen, die für die Produktionssteuerung und Leistungsanalyse notwendig sind.

---

# CAP.M2S.020 – Condition Management (L1)

- **Capability Identifier:** `CAP.M2S.020`
- **Level:** L1
- **Capability Level 1:** Condition Management
- **Leitmotiv / Rolle:** Operational loop - Sense: We monitor the real-time status
- **Description (short):** Continuously monitoring machine, process, and material conditions in real-time to identify patterns and potential issues.
- **Description (detailed):** Continuously captures and visualizes condition data from assets and processes to track operational status live. The goal is to ensure stable operation and early detection of deviation trends before a fault occurs.
- **Description (German):** Erfasst und visualisiert kontinuierlich Zustandsdaten von Anlagen und Prozessen, um den Betriebsstatus live zu verfolgen. Das Ziel ist es, einen stabilen Betrieb zu gewährleisten und Abweichungstrends frühzeitig zu erkennen, bevor ein Fehler auftritt.

---

## CAP.M2S.020.010 – Condition Visualization (L2)

- **Capability Identifier:** `CAP.M2S.020.010`
- **Level:** L2
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization
- **Description (short):** Graphically displaying real-time condition data in dashboards and asset views.
- **Description (detailed):** Provides user-specific views (e.g., for maintenance staff, operators, supervisors) of live data such as process curves, machine states (e.g., signal light status), and sensor values to enable rapid situational assessment.
- **Description (German):** Bietet benutzerspezifische Ansichten (z.B. für Wartungspersonal, Bediener, Vorgesetzte) von Live-Daten wie Prozesskurven, Maschinenzuständen (z.B. Signallicht-Status) und Sensorwerten, um eine schnelle Situationsbeurteilung zu ermöglichen.

### CAP.M2S.020.010.010 – Monitor Machine Conditions (L3)

- **Capability Identifier:** `CAP.M2S.020.010.010`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Machine Conditions
- **Description (short):** Visualizing the live status of machines and equipment (e.g., running, fault, idle).
- **Description (detailed):** Displays the current operating status of machines based on PLC signals or other sensor data, often as a signal light system (e.g., according to VDMA standards).
- **Description (German):** Zeigt den aktuellen Betriebsstatus von Maschinen basierend auf SPS-Signalen oder anderen Sensordaten an, oft als Signallichtsystem (z.B. nach VDMA-Standards).

### CAP.M2S.020.010.020 – Monitor Process Curves (L3)

- **Capability Identifier:** `CAP.M2S.020.010.020`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Process Curves
- **Description (short):** Graphically displaying time-series data of critical process parameters (e.g., pressure, temperature, speed).
- **Description (detailed):** Visualizes high-resolution process data in curve charts to assess process stability in real-time and perform pattern comparisons (e.g., Golden Batch).
- **Description (German):** Visualisiert hochauflösende Prozessdaten in Kurvendiagrammen, um Prozessstabilität in Echtzeit zu bewerten und Mustervergleiche durchzuführen (z.B. Golden Batch).

### CAP.M2S.020.010.030 – Monitor Process Results (L3)

- **Capability Identifier:** `CAP.M2S.020.010.030`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Process Results
- **Description (short):** Tracking quality and performance results (e.g., good/scrap counters, cycle time) in real-time.
- **Description (detailed):** Displays live result data such as produced quantities, scrap rates, or current cycle times to monitor target achievement during ongoing operation.
- **Description (German):** Zeigt Live-Ergebnisdaten wie produzierte Mengen, Ausschussraten oder aktuelle Zykluszeiten an, um die Zielerreichung während des laufenden Betriebs zu überwachen.

### CAP.M2S.020.010.040 – Monitor Tool Conditions (L3)

- **Capability Identifier:** `CAP.M2S.020.010.040`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Tool Conditions
- **Description (short):** Monitoring condition data of tools (e.g., remaining life, wear).
- **Description (detailed):** Tracks the condition of critical tools based on usage data (e.g., cycles, operating hours) and proactively warns of necessary changes or maintenance.
- **Description (German):** Verfolgt den Zustand kritischer Werkzeuge basierend auf Nutzungsdaten (z.B. Zyklen, Betriebsstunden) und warnt proaktiv vor notwendigen Wechseln oder Wartungen.

### CAP.M2S.020.010.050 – Monitor Material Availability (L3)

- **Capability Identifier:** `CAP.M2S.020.010.050`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Material Availability
- **Description (short):** Displaying live inventory and availability of parts and materials at the line.
- **Description (detailed):** Visualizes current stock levels in buffers and at workstations to detect material shortages early and alert logistics.
- **Description (German):** Visualisiert aktuelle Lagerbestände in Puffern und an Arbeitsplätzen, um Materialengpässe frühzeitig zu erkennen und die Logistik zu alarmieren.

### CAP.M2S.020.010.060 – Monitor Sensor Data (L3)

- **Capability Identifier:** `CAP.M2S.020.010.060`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Sensor Data
- **Description (short):** Visualizing raw data from specific sensors (e.g., vibration, acoustic) in real-time.
- **Description (detailed):** Displays detailed data from special condition monitoring sensors used for in-depth analysis by experts (e.g., maintenance engineers).
- **Description (German):** Zeigt detaillierte Daten von speziellen Condition-Monitoring-Sensoren an, die für tiefgehende Analysen durch Experten verwendet werden (z.B. Wartungsingenieure).

### CAP.M2S.020.010.080 – Monitor Part State (L3)

- **Capability Identifier:** `CAP.M2S.020.010.080`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Condition Visualization (`CAP.M2S.020.010`)
- **Capability Level 3:** Monitor Part State
- **Description (short):** Tracking the state and position of individual components or assemblies in the process.
- **Description (detailed):** Enables the tracking of individual parts (part traceability) and their processing or quality status at various points in the production process.
- **Description (German):** Ermöglicht die Verfolgung einzelner Teile (Teileverfolgbarkeit) und ihres Bearbeitungs- oder Qualitätsstatus an verschiedenen Punkten im Produktionsprozess.

---

## CAP.M2S.020.020 – Anomaly Detection (L2)

- **Capability Identifier:** `CAP.M2S.020.020`
- **Level:** L2
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Anomaly Detection
- **Description (short):** Automatically identifying deviations from normal behavior in real-time data streams using AI-based models.
- **Description (detailed):** Uses machine learning models (e.g., autoencoders, clustering) to continuously analyze sensor and process data and detect patterns that deviate from learned "good" process behavior. This enables early warnings before a defined limit is breached.
- **Description (German):** Verwendet maschinelle Lernmodelle (z.B. Autoencoder, Clustering), um Sensor- und Prozessdaten kontinuierlich zu analysieren und Muster zu erkennen, die vom erlernten "guten" Prozessverhalten abweichen. Dies ermöglicht Frühwarnungen, bevor eine definierte Grenze überschritten wird.

### CAP.M2S.020.020.010 – Detect Anomalies (L3)

- **Capability Identifier:** `CAP.M2S.020.020.010`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Anomaly Detection (`CAP.M2S.020.020`)
- **Capability Level 3:** Detect Anomalies
- **Description (short):** Recognizing patterns in real-time data streams that deviate from learned normal behavior.
- **Description (detailed):** Applies trained AI models to incoming data streams to identify anomalies and trigger alerts for further investigation or action.
- **Description (German):** Wendet trainierte KI-Modelle auf eingehende Datenströme an, um Anomalien zu identifizieren und Warnungen für weitere Untersuchungen oder Maßnahmen auszulösen.

### CAP.M2S.020.020.020 – Conduct Prescriptive Actions (L3)

- **Capability Identifier:** `CAP.M2S.020.020.020`
- **Level:** L3
- **Capability Level 1:** Condition Management (`CAP.M2S.020`)
- **Capability Level 2:** Anomaly Detection (`CAP.M2S.020.020`)
- **Capability Level 3:** Conduct Prescriptive Actions
- **Description (short):** Generating and triggering specific action recommendations to optimize or prevent problems based on predictions or analyses.
- **Description (detailed):** Derives concrete, optimized action instructions from detected anomalies or forecasts (e.g., 'reduce parameter X by 5%', 'schedule maintenance in 3 hours'). Execution is managed by 'Task Management'.
- **Description (German):** Leitet konkrete, optimierte Handlungsanweisungen aus erkannten Anomalien oder Prognosen ab (z.B. 'Parameter X um 5% reduzieren', 'Wartung in 3 Stunden einplanen'). Die Ausführung wird durch 'Task Management' verwaltet.

---

# CAP.M2S.030 – Deviation Management (L1)

- **Capability Identifier:** `CAP.M2S.030`
- **Level:** L1
- **Capability Level 1:** Deviation Management
- **Leitmotiv / Rolle:** Operational loop – Respond: We respond to specific problems
- **Description (short):** Systematically detecting, documenting, analyzing, and resolving deviations from specified standards or expectations.
- **Description (detailed):** Encompasses the entire reactive process triggered by a rule violation or a detected anomaly. The goal is the rapid restoration of the target state and the sustainable elimination of the root cause to prevent recurrence.
- **Description (German):** Umfasst den gesamten reaktiven Prozess, der durch eine Regelverletzung oder eine erkannte Anomalie ausgelöst wird. Das Ziel ist die schnelle Wiederherstellung des Sollzustands und die nachhaltige Beseitigung der Grundursache, um ein Wiederauftreten zu verhindern.

---

## CAP.M2S.030.010 – Deviation Detection (L2)

- **Capability Identifier:** `CAP.M2S.030.010`
- **Level:** L2
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Detection
- **Description (short):** Identifying deviations from the target state through manual or automated methods.
- **Description (detailed):** Determines that an event or state is outside of defined tolerances or rules. This is the trigger for the deviation process.
- **Description (German):** Bestimmt, dass ein Ereignis oder Zustand außerhalb definierter Toleranzen oder Regeln liegt. Dies ist der Auslöser für den Abweichungsprozess.

### CAP.M2S.030.010.010 – Detect Deviations Manually (L3)

- **Capability Identifier:** `CAP.M2S.030.010.010`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Detection (`CAP.M2S.030.010`)
- **Capability Level 3:** Detect Deviations Manually
- **Description (short):** Detecting deviations through human observation, inspection, or review.
- **Description (detailed):** Allows an operator or inspector to identify a deviation (e.g., quality issue, machine fault) and report it in the system, e.g., via an Andon system or HMI.
- **Description (German):** Ermöglicht es einem Bediener oder Prüfer, eine Abweichung zu identifizieren (z.B. Qualitätsproblem, Maschinenfehler) und sie im System zu melden, z.B. über ein Andon-System oder HMI.

### CAP.M2S.030.010.020 – Detect Deviations via Rules (L3)

- **Capability Identifier:** `CAP.M2S.030.010.020`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Detection (`CAP.M2S.030.010`)
- **Capability Level 3:** Detect Deviations via Rules
- **Description (short):** Automatically detecting deviations by checking thresholds, trends, or logical rules.
- **Description (detailed):** Continuously monitors data streams and triggers an alarm when predefined rules (e.g., SPC rules, threshold violations) are breached. This is the classic, non-AI-based automated detection.
- **Description (German):** Überwacht kontinuierlich Datenströme und löst einen Alarm aus, wenn vordefinierte Regeln (z.B. SPC-Regeln, Grenzwertverletzungen) verletzt werden. Dies ist die klassische, nicht-KI-basierte automatisierte Erkennung.

---

## CAP.M2S.030.020 – Deviation Documentation (L2)

- **Capability Identifier:** `CAP.M2S.030.020`
- **Level:** L2
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Documentation
- **Description (short):** Systematically and traceably recording all relevant information about an occurred deviation.
- **Description (detailed):** Ensures the complete and standardized documentation of deviations to enable transparent analysis and tracking, and to meet audit requirements.
- **Description (German):** Stellt die vollständige und standardisierte Dokumentation von Abweichungen sicher, um transparente Analysen und Verfolgung zu ermöglichen und Audit-Anforderungen zu erfüllen.

### CAP.M2S.030.020.010 – Document Deviations Manually (L3)

- **Capability Identifier:** `CAP.M2S.030.020.010`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Documentation (`CAP.M2S.030.020`)
- **Capability Level 3:** Document Deviations Manually
- **Description (short):** Manually recording details of a deviation by the responsible employee.
- **Description (detailed):** Allows personnel to capture contextual information about a deviation, e.g., problem description, photos, or initial observations via an HMI or mobile device.
- **Description (German):** Ermöglicht es dem Personal, Kontextinformationen über eine Abweichung zu erfassen, z.B. Problembeschreibung, Fotos oder erste Beobachtungen über ein HMI oder mobiles Gerät.

### CAP.M2S.030.020.020 – Document Deviations Automatically (L3)

- **Capability Identifier:** `CAP.M2S.030.020.020`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Documentation (`CAP.M2S.030.020`)
- **Capability Level 3:** Document Deviations Automatically
- **Description (short):** Automatically capturing system and process data at the time of the deviation.
- **Description (detailed):** Automatically logs all relevant context data (e.g., process parameters, asset status, order data) at the time of deviation detection to ensure a "digital forensic trail" for later analysis.
- **Description (German):** Protokolliert automatisch alle relevanten Kontextdaten (z.B. Prozessparameter, Anlagenstatus, Auftragsdaten) zum Zeitpunkt der Abweichungserkennung, um eine "digitale Forensikspur" für spätere Analysen sicherzustellen.

### CAP.M2S.030.020.030 – Notify Stakeholders (L3)

- **Capability Identifier:** `CAP.M2S.030.020.030`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Deviation Documentation (`CAP.M2S.030.020`)
- **Capability Level 3:** Notify Stakeholders
- **Description (short):** Automatically or manually informing relevant people or groups about a deviation.
- **Description (detailed):** Ensures that the right people (e.g., supervisor, maintenance, quality assurance) are informed through defined channels (e.g., email, pager, dashboard) depending on the type and severity of the deviation.
- **Description (German):** Stellt sicher, dass die richtigen Personen (z.B. Vorgesetzte, Wartung, Qualitätssicherung) über definierte Kanäle (z.B. E-Mail, Pager, Dashboard) informiert werden, abhängig von Art und Schwere der Abweichung.

---

## CAP.M2S.030.030 – Root Cause Analysis and Action Definition (L2)

- **Capability Identifier:** `CAP.M2S.030.030`
- **Level:** L2
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition
- **Description (short):** Analyzing a deviation to identify its root cause and defining appropriate countermeasures.
- **Description (detailed):** Involves the systematic investigation of a deviation to find the true cause (not just treat the symptom) and determine the most effective corrective and preventive actions.
- **Description (German):** Beinhaltet die systematische Untersuchung einer Abweichung, um die wahre Ursache zu finden (nicht nur das Symptom zu behandeln) und die wirksamsten Korrektur- und Präventivmaßnahmen zu bestimmen.

### CAP.M2S.030.030.010 – Analyze Deviation Impact (L3)

- **Capability Identifier:** `CAP.M2S.030.030.010`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Analyze Deviation Impact
- **Description (short):** Assessing the consequences of a deviation on quality, cost, delivery, and safety.
- **Description (detailed):** Analyzes the immediate and potential effects of a deviation (e.g., how many parts are affected, is there a safety risk?) to determine the priority and urgency of resolution.
- **Description (German):** Analysiert die unmittelbaren und potentiellen Auswirkungen einer Abweichung (z.B. wie viele Teile sind betroffen, besteht ein Sicherheitsrisiko?), um Priorität und Dringlichkeit der Lösung zu bestimmen.

### CAP.M2S.030.030.020 – Define Countermeasures (L3)

- **Capability Identifier:** `CAP.M2S.030.030.020`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Define Countermeasures
- **Description (short):** Defining immediate, corrective, and preventive actions to resolve a deviation and its root cause.
- **Description (detailed):** Defines the specific actions required to contain the problem (immediate action), correct the failure (corrective action), and prevent recurrence (preventive action). These actions are created as tasks in Task Management.
- **Description (German):** Definieren von spezifischen Maßnahmen, die erforderlich sind, um das Problem einzudämmen (Sofortmaßnahme), den Fehler zu korrigieren (Korrekturmaßnahme) und ein Wiederauftreten zu verhindern (Präventivmaßnahme). Diese Maßnahmen werden als Aufgaben im Task Management erstellt.

### CAP.M2S.030.030.030 – Analyze Root Causes (L3)

- **Capability Identifier:** `CAP.M2S.030.030.030`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Analyze Root Causes
- **Description (short):** Applying structured methods to identify the underlying cause(s) of a deviation.
- **Description (detailed):** Conducts a systematic root cause analysis using established methods (e.g., 5 Whys, Ishikawa/Fishbone diagram) to find the true source of the problem and enable sustainable solutions.
- **Description (German):** Führt eine systematische Grundursachenanalyse mit etablierten Methoden durch (z.B. 5 Warum, Ishikawa/Fischgräten-Diagramm), um die wahre Quelle des Problems zu finden und nachhaltige Lösungen zu ermöglichen.

### CAP.M2S.030.030.040 – Assess and Document Risks (L3)

- **Capability Identifier:** `CAP.M2S.030.030.040`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Assess and Document Risks
- **Description (short):** Identifying and assessing risks resulting from the deviation or the countermeasures.
- **Description (detailed):** Evaluates potential risks associated with the deviation itself or the planned actions (e.g., implementation risk, residual risk after implementation) to make informed decisions.
- **Description (German):** Bewertet potentielle Risiken, die mit der Abweichung selbst oder den geplanten Maßnahmen verbunden sind (z.B. Implementierungsrisiko, Restrisiko nach Implementierung), um informierte Entscheidungen zu treffen.

### CAP.M2S.030.030.050 – Provide Historical Data (L3)

- **Capability Identifier:** `CAP.M2S.030.030.050`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Provide Historical Data
- **Description (short):** Providing data from past, similar deviations for analysis.
- **Description (detailed):** Allows access to a knowledge base of historical deviation and resolution data to accelerate the current analysis and learn from past experiences.
- **Description (German):** Ermöglicht den Zugang zu einer Wissensbasis historischer Abweichungs- und Lösungsdaten, um die aktuelle Analyse zu beschleunigen und aus vergangenen Erfahrungen zu lernen.

### CAP.M2S.030.030.060 – Incorporate Supplier Data in Analysis (L3)

- **Capability Identifier:** `CAP.M2S.030.030.060`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Root Cause Analysis and Action Definition (`CAP.M2S.030.030`)
- **Capability Level 3:** Incorporate Supplier Data in Analysis
- **Description (short):** Enriching deviation analysis with quality data from suppliers.
- **Description (detailed):** Involves accessing and using supplier-provided quality data (e.g., measurement protocols, batch certificates) during a root cause analysis to determine if an external part caused the production issue. This is a key enabler for end-to-end traceability and effective problem resolution with suppliers.
- **Description (German):** Beinhaltet den Zugriff auf und die Nutzung von lieferantenbereitgestellten Qualitätsdaten (z.B. Messprotokolle, Chargenzertifikate) während einer Grundursachenanalyse, um zu bestimmen, ob ein externes Teil das Produktionsproblem verursacht hat. Dies ist ein Schlüsselelement für End-to-End-Rückverfolgbarkeit und effektive Problemlösung mit Lieferanten.

---

## CAP.M2S.030.040 – Action Management (L2)

- **Capability Identifier:** `CAP.M2S.030.040`
- **Level:** L2
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Action Management
- **Description (short):** Structurally managing the implementation of corrective and preventive actions, including tracking and effectiveness checks.
- **Description (detailed):** Covers the control, execution, and monitoring of all defined actions. Ensures that tasks are assigned, completed on time, and their effectiveness is verified to formally close the deviation process.
- **Description (German):** Umfasst die Kontrolle, Ausführung und Überwachung aller definierten Maßnahmen. Stellt sicher, dass Aufgaben zugewiesen, rechtzeitig abgeschlossen werden und ihre Wirksamkeit überprüft wird, um den Abweichungsprozess formal zu schließen.

### CAP.M2S.030.040.010 – Execute Corrective Actions (L3)

- **Capability Identifier:** `CAP.M2S.030.040.010`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Action Management (`CAP.M2S.030.040`)
- **Capability Level 3:** Execute Corrective Actions
- **Description (short):** Carrying out actions to eliminate the cause of an occurred deviation.
- **Description (detailed):** Executes the defined actions that eliminate the identified root cause to permanently resolve the problem. Execution is managed via Task Management.
- **Description (German):** Führt die definierten Maßnahmen aus, die die identifizierte Grundursache beseitigen, um das Problem dauerhaft zu lösen. Die Ausführung wird über Task Management verwaltet.

### CAP.M2S.030.040.020 – Execute Preventive Actions (L3)

- **Capability Identifier:** `CAP.M2S.030.040.020`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Action Management (`CAP.M2S.030.040`)
- **Capability Level 3:** Execute Preventive Actions
- **Description (short):** Carrying out actions to prevent the occurrence of potential deviations.
- **Description (detailed):** Implements actions aimed at eliminating the causes of potential failures before they occur. This is a sign of a mature improvement process.
- **Description (German):** Implementiert Maßnahmen, die darauf abzielen, die Ursachen potentieller Ausfälle zu beseitigen, bevor sie auftreten. Dies ist ein Zeichen eines reifen Verbesserungsprozesses.

### CAP.M2S.030.040.040 – Manage Escalations (L3)

- **Capability Identifier:** `CAP.M2S.030.040.040`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Action Management (`CAP.M2S.030.040`)
- **Capability Level 3:** Manage Escalations
- **Description (short):** Structurally managing escalations when deviations cannot be resolved within the defined time or competence.
- **Description (detailed):** Defines and controls the process for escalating deviations to higher management levels or specialized support teams, including tracking and reporting.
- **Description (German):** Definiert und kontrolliert den Prozess für die Eskalation von Abweichungen an höhere Managementebenen oder spezialisierte Support-Teams, einschließlich Verfolgung und Berichterstattung.

### CAP.M2S.030.040.050 – Check Effectiveness (L3)

- **Capability Identifier:** `CAP.M2S.030.040.050`
- **Level:** L3
- **Capability Level 1:** Deviation Management (`CAP.M2S.030`)
- **Capability Level 2:** Action Management (`CAP.M2S.030.040`)
- **Capability Level 3:** Check Effectiveness
- **Description (short):** Verifying whether the implemented actions have successfully and sustainably eliminated the root cause.
- **Description (detailed):** Defines and conducts a review after a specified period to validate that the implemented corrective and preventive actions were effective and that the deviation has not recurred.
- **Description (German):** Definiert und führt eine Überprüfung nach einer bestimmten Zeit durch, um zu validieren, dass die implementierten Korrektur- und Präventivmaßnahmen wirksam waren und die Abweichung nicht wieder aufgetreten ist.

---

# CAP.M2S.040 – Performance Management (L1)

- **Capability Identifier:** `CAP.M2S.040`
- **Level:** L1
- **Capability Level 1:** Performance Management
- **Leitmotiv / Rolle:** Strategic Loop - Analyze & Improve (OEE): We analyze aggregate performance and systematically improve
- **Description (short):** Systematically measuring, analyzing, reporting, and improving operational performance using Key Performance Indicators (KPIs).
- **Description (detailed):** Encompasses the entire PDCA (Plan-Do-Check-Act) cycle for continuous performance improvement. It transforms data generated in other capabilities into aggregated performance metrics, analyzes them, uncovers improvement potentials, and manages their implementation.
- **Description (German):** Umfasst den gesamten PDCA-Zyklus (Plan-Do-Check-Act) für kontinuierliche Leistungsverbesserung. Es transformiert in anderen Fähigkeiten generierte Daten in aggregierte Leistungsmetriken, analysiert sie, deckt Verbesserungspotentiale auf und verwaltet deren Implementierung.

---

## CAP.M2S.040.010 – KPI Management (L2)

- **Capability Identifier:** `CAP.M2S.040.010`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management
- **Description (short):** Managing the entire lifecycle of key performance indicators, from definition and calculation to visualization and reporting.
- **Description (detailed):** Ensures the standardized and consistent handling of performance indicators throughout the company to enable comparable and traceable performance measurement.
- **Description (German):** Stellt die standardisierte und konsistente Handhabung von Leistungsindikatoren im gesamten Unternehmen sicher, um vergleichbare und nachvollziehbare Leistungsmessung zu ermöglichen.

### CAP.M2S.040.010.010 – Collect KPI Data (L3)

- **Capability Identifier:** `CAP.M2S.040.010.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Collect KPI Data
- **Description (short):** Gathering the base data and metrics from various source systems required for KPI calculation.
- **Description (detailed):** Collects the raw data needed as input for the calculation of KPIs (e.g., produced quantity, run time, downtime duration). This data comes from the L1 'Data Acquisition'.
- **Description (German):** Sammelt die Rohdaten, die als Eingabe für die Berechnung von KPIs benötigt werden (z.B. produzierte Menge, Laufzeit, Stillstandsdauer). Diese Daten stammen aus der L1 'Datenerfassung'.

### CAP.M2S.040.010.020 – Calculate KPIs (L3)

- **Capability Identifier:** `CAP.M2S.040.010.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Calculate KPIs
- **Description (short):** Automatically or manually calculating key performance indicator values based on defined formulas.
- **Description (detailed):** Performs the calculation of KPIs according to centrally defined and versioned business rules (e.g., calculating OEE from runtime, produced quantity, and good parts).
- **Description (German):** Führt die Berechnung von KPIs gemäß zentral definierten und versionierten Geschäftsregeln durch (z.B. Berechnung der OEE aus Laufzeit, produzierter Menge und Gutteilen).

### CAP.M2S.040.010.030 – Manage KPI Targets (L3)

- **Capability Identifier:** `CAP.M2S.040.010.030`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Manage KPI Targets
- **Description (short):** Defining, adjusting, and tracking target values for key performance indicators.
- **Description (detailed):** Enables the setting of target and limit values for KPIs at various levels (e.g., line, plant, corporate) to evaluate performance against company goals.
- **Description (German):** Ermöglicht die Festlegung von Ziel- und Grenzwerten für KPIs auf verschiedenen Ebenen (z.B. Linie, Werk, Unternehmen), um die Leistung gegen Unternehmensziele zu bewerten.

### CAP.M2S.040.010.040 – Visualize KPIs (L3)

- **Capability Identifier:** `CAP.M2S.040.010.040`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Visualize KPIs
- **Description (short):** Graphically displaying KPIs and their trends in dashboards and reports.
- **Description (detailed):** Presents KPIs in appropriate visualization formats (e.g., gauges, bar charts, time series) to allow for quick and intuitive interpretation of performance.
- **Description (German):** Präsentiert KPIs in geeigneten Visualisierungsformaten (z.B. Messgeräte, Balkendiagramme, Zeitreihen), um eine schnelle und intuitive Interpretation der Leistung zu ermöglichen.

### CAP.M2S.040.010.050 – Create KPI Reports (L3)

- **Capability Identifier:** `CAP.M2S.040.010.050`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Create KPI Reports
- **Description (short):** Creating and distributing standardized or ad-hoc performance reports.
- **Description (detailed):** Generates and distributes reports on a regular basis (e.g., daily shift report) or on-demand, summarizing performance data for different target audiences.
- **Description (German):** Generiert und verteilt Berichte regelmäßig (z.B. täglicher Schichtbericht) oder auf Anfrage und fasst Leistungsdaten für verschiedene Zielgruppen zusammen.

### CAP.M2S.040.010.060 – Manage KPI Catalog (L3)

- **Capability Identifier:** `CAP.M2S.040.010.060`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** KPI Management (`CAP.M2S.040.010`)
- **Capability Level 3:** Manage KPI Catalog
- **Description (short):** Centrally defining, storing, and versioning KPI definitions and their calculation logic.
- **Description (detailed):** Serves as the "single source of truth" for all KPIs in the company. Uniquely defines each indicator (formula, data sources, dimensions) and manages its versions to ensure enterprise-wide consistency (e.g., Bosch Production System Data Model).
- **Description (German):** Dient als die "einzige Quelle der Wahrheit" für alle KPIs im Unternehmen. Definiert eindeutig jeden Indikator (Formel, Datenquellen, Dimensionen) und verwaltet seine Versionen, um unternehmensweite Konsistenz sicherzustellen (z.B. Bosch Production System Data Model).

---

## CAP.M2S.040.020 – Performance Data Analytics (L2)

- **Capability Identifier:** `CAP.M2S.040.020`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Performance Data Analytics
- **Description (short):** Analyzing aggregated performance data to identify trends, patterns, and improvement potential.
- **Description (detailed):** Uses historical KPI data to systematically identify the biggest loss drivers, evaluate the effectiveness of improvement measures, and perform cross-site comparisons.
- **Description (German):** Nutzt historische KPI-Daten, um systematisch die größten Verlustverursacher zu identifizieren, die Wirksamkeit von Verbesserungsmaßnahmen zu bewerten und standortübergreifende Vergleiche durchzuführen.

### CAP.M2S.040.020.010 – Analyze Performance Drivers (L3)

- **Capability Identifier:** `CAP.M2S.040.020.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Performance Data Analytics (`CAP.M2S.040.020`)
- **Capability Level 3:** Analyze Performance Drivers
- **Description (short):** Analyzing top-level KPIs (e.g., OEE) to identify the main loss drivers and contributing factors.
- **Description (detailed):** Performs drill-down analyses of main KPIs to understand the biggest influencing factors on performance (e.g., analysis of OEE losses by reason for downtime, speed losses, etc.). This includes all features that increase the transparency of actual deviations, leading to faster and more informed human decisions.
- **Description (German):** Führt Drill-Down-Analysen der Haupt-KPIs durch, um die größten Einflussfaktoren auf die Leistung zu verstehen (z.B. Analyse von OEE-Verlusten nach Stillstandsgrund, Geschwindigkeitsverluste, etc.).

### CAP.M2S.040.020.020 – Benchmark Performance (L3)

- **Capability Identifier:** `CAP.M2S.040.020.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Performance Data Analytics (`CAP.M2S.040.020`)
- **Capability Level 3:** Benchmark Performance
- **Description (short):** Comparing own KPIs with internal (e.g., other lines/plants) and external benchmarks.
- **Description (detailed):** Systematically compares own performance against that of other organizational units (internal benchmarking) or competitors (external benchmarking) to determine one's own position and derive realistic goals.
- **Description (German):** Vergleicht systematisch die eigene Leistung mit der anderer Organisationseinheiten (internes Benchmarking) oder Konkurrenten (externes Benchmarking), um die eigene Position zu bestimmen und realistische Ziele abzuleiten.

### CAP.M2S.040.020.030 – Simulate Performance Scenarios (L3)

- **Capability Identifier:** `CAP.M2S.040.020.030`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Performance Data Analytics (`CAP.M2S.040.020`)
- **Capability Level 3:** Simulate Performance Scenarios
- **Description (short):** Simulating 'what-if' scenarios to predict the impact of changes on performance KPIs.
- **Description (detailed):** Performs model-based simulations to evaluate the effects of potential process changes (e.g., modified parameters, different line speeds) on key performance indicators like output, cycle time, or energy consumption before implementing them in the real world. This capability is typically enabled by a Digital Twin of the process or asset.
- **Description (German):** Führt modellbasierte Simulationen durch, um die Auswirkungen potentieller Prozessänderungen (z.B. modifizierte Parameter, verschiedene Liniengeschwindigkeiten) auf wichtige Leistungsindikatoren wie Ausstoß, Zykluszeit oder Energieverbrauch zu bewerten, bevor sie in der realen Welt implementiert werden. Diese Fähigkeit wird typischerweise durch einen Digital Twin des Prozesses oder der Anlage ermöglicht.

---

## CAP.M2S.040.030 – Shop Floor Management Process (L2)

- **Capability Identifier:** `CAP.M2S.040.030`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Shop Floor Management Process
- **Description (short):** Structurally conducting regular communication meetings (e.g., shift handover, daily stand-up) to control and improve operational performance.
- **Description (detailed):** Defines and supports the standardized flow of communication cascades in the plant (from operator to plant manager) to discuss performance topics, define actions, and track them in a structured way.
- **Description (German):** Definiert und unterstützt den standardisierten Ablauf von Kommunikationskaskaden im Werk (vom Bediener zum Werksleiter), um Leistungsthemen zu diskutieren, Maßnahmen zu definieren und sie strukturiert zu verfolgen.

### CAP.M2S.040.030.010 – Organize Routine Meetings (L3)

- **Capability Identifier:** `CAP.M2S.040.030.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Shop Floor Management Process (`CAP.M2S.040.030`)
- **Capability Level 3:** Organize Routine Meetings
- **Description (short):** Planning and structuring shop floor management meetings according to a standard.
- **Description (detailed):** Supports the organization of regular meetings with agenda templates, participant management, and the provision of the correct KPI dashboards for each meeting.
- **Description (German):** Unterstützt die Organisation regelmäßiger Meetings mit Agenda-Vorlagen, Teilnehmerverwaltung und der Bereitstellung der korrekten KPI-Dashboards für jedes Meeting.

### CAP.M2S.040.030.020 – Document Meeting Content (L3)

- **Capability Identifier:** `CAP.M2S.040.030.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Shop Floor Management Process (`CAP.M2S.040.030`)
- **Capability Level 3:** Document Meeting Content
- **Description (short):** Capturing decisions, deviations, and defined actions during a routine meeting.
- **Description (detailed):** Ensures that the topics discussed, decisions made, and tasks assigned (linked to Task Management) during the meeting are documented in a structured manner.
- **Description (German):** Stellt sicher, dass die diskutierten Themen, getroffenen Entscheidungen und zugewiesenen Aufgaben (verknüpft mit Task Management) während des Meetings strukturiert dokumentiert werden.

### CAP.M2S.040.030.040 – Control Communication Cascade (L3)

- **Capability Identifier:** `CAP.M2S.040.030.040`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Shop Floor Management Process (`CAP.M2S.040.030`)
- **Capability Level 3:** Control Communication Cascade
- **Description (short):** Controlling the flow of information and the escalation of topics through the various levels of routine communication.
- **Description (detailed):** Supports the transfer of relevant information and the escalation of problems from one hierarchical level of routine meetings to the next (e.g., from the line meeting to the area meeting).
- **Description (German):** Unterstützt die Übertragung relevanter Informationen und die Eskalation von Problemen von einer hierarchischen Ebene der Routinemeetings zur nächsten (z.B. vom Linienmeeting zum Bereichsmeeting).

---

## CAP.M2S.040.040 – Dashboard Management (L2)

- **Capability Identifier:** `CAP.M2S.040.040`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Dashboard Management
- **Description (short):** Managing the lifecycle of dashboards from creation and deployment to governance.
- **Description (detailed):** Includes the configuration, administration, and deployment of dashboards for various user groups and use cases to visualize performance data and condition information.
- **Description (German):** Umfasst die Konfiguration, Administration und Bereitstellung von Dashboards für verschiedene Benutzergruppen und Anwendungsfälle zur Visualisierung von Leistungsdaten und Zustandsinformationen.

### CAP.M2S.040.040.010 – Configure and Manage Dashboards (L3)

- **Capability Identifier:** `CAP.M2S.040.040.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Dashboard Management (`CAP.M2S.040.040`)
- **Capability Level 3:** Configure and Manage Dashboards
- **Description (short):** Creating, customizing, and managing dashboards, including data integration and user access.
- **Description (detailed):** Allows authorized users (e.g., Solution Architects) to create new dashboards, customize existing ones, and control access rights for end-users.
- **Description (German):** Ermöglicht autorisierten Benutzern (z.B. Solution Architects), neue Dashboards zu erstellen, bestehende anzupassen und Zugriffsrechte für Endbenutzer zu steuern.

### CAP.M2S.040.040.020 – Visualize BMLP Standard Content (L3)

- **Capability Identifier:** `CAP.M2S.040.040.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Dashboard Management (`CAP.M2S.040.040`)
- **Capability Level 3:** Visualize BMLP Standard Content
- **Description (short):** Displaying predefined KPIs and layouts from the standard BMLP solution in dashboards.
- **Description (detailed):** Ensures that the standardized content and KPIs of the BMLP platform (e.g., Bosch Production System KPIs) are visualized uniformly across plants to ensure comparability.
- **Description (German):** Stellt sicher, dass die standardisierten Inhalte und KPIs der BMLP-Plattform (z.B. Bosch Production System KPIs) einheitlich über Werke hinweg visualisiert werden, um Vergleichbarkeit zu gewährleisten.

### CAP.M2S.040.040.030 – Visualize Plant-Specific Content (L3)

- **Capability Identifier:** `CAP.M2S.040.040.030`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Dashboard Management (`CAP.M2S.040.040`)
- **Capability Level 3:** Visualize Plant-Specific Content
- **Description (short):** Integrating plant-specific data sources, KPIs, and visual elements into dashboards.
- **Description (detailed):** Allows plants to integrate their own local data sources and indicators into their dashboards, in addition to the BMLP standards, to meet specific requirements.
- **Description (German):** Ermöglicht es Werken, ihre eigenen lokalen Datenquellen und Indikatoren zusätzlich zu den BMLP-Standards in ihre Dashboards zu integrieren, um spezifische Anforderungen zu erfüllen.

### CAP.M2S.040.040.040 – Visualize ERP Content (L3)

- **Capability Identifier:** `CAP.M2S.040.040.040`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Dashboard Management (`CAP.M2S.040.040`)
- **Capability Level 3:** Visualize ERP Content
- **Description (short):** Integrating and displaying relevant data from ERP systems in dashboards.
- **Description (detailed):** Visualizes context information from the ERP system (e.g., customer orders, planned quantities, personnel availability) directly in the production dashboards.
- **Description (German):** Visualisiert Kontextinformationen aus dem ERP-System (z.B. Kundenaufträge, geplante Mengen, Personalverfügbarkeit) direkt in den Produktions-Dashboards.

---

## CAP.M2S.040.050 – Continuous Improvement Process (CIP) (L2)

- **Capability Identifier:** `CAP.M2S.040.050`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Continuous Improvement Process (CIP)
- **Description (short):** Systematically and methodically implementing improvement initiatives for sustainable performance increase.
- **Description (detailed):** Covers the entire lifecycle of improvement activities, from problem identification and methodical resolution (e.g., PDCA, A3) to anchoring the new standard and ensuring sustainability.
- **Description (German):** Umfasst den gesamten Lebenszyklus von Verbesserungsaktivitäten, von der Problemidentifikation und methodischen Lösung (z.B. PDCA, A3) bis zur Verankerung des neuen Standards und Sicherstellung der Nachhaltigkeit.

### CAP.M2S.040.050.010 – Control PDCA Cycle (L3)

- **Capability Identifier:** `CAP.M2S.040.050.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Continuous Improvement Process (CIP) (`CAP.M2S.040.050`)
- **Capability Level 3:** Control PDCA Cycle
- **Description (short):** Applying the Plan-Do-Check-Act cycle as a methodical approach to problem-solving.
- **Description (detailed):** Guides the user through the standardized phases of the PDCA cycle: define the problem and plan (Plan), implement actions (Do), check results (Check), and standardize the process or adjust (Act).
- **Description (German):** Führt den Benutzer durch die standardisierten Phasen des PDCA-Zyklus: Problem definieren und planen (Plan), Maßnahmen implementieren (Do), Ergebnisse prüfen (Check) und Prozess standardisieren oder anpassen (Act).

### CAP.M2S.040.050.020 – Ensure Process Sustainability (L3)

- **Capability Identifier:** `CAP.M2S.040.050.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Continuous Improvement Process (CIP) (`CAP.M2S.040.050`)
- **Capability Level 3:** Ensure Process Sustainability
- **Description (short):** Ensuring the long-term stability and effectiveness of process improvements.
- **Description (detailed):** Defines and monitors measures (e.g., regular audits, control chart monitoring) to ensure that achieved improvements are permanently maintained and there are no regressions to old process states.
- **Description (German):** Definiert und überwacht Maßnahmen (z.B. regelmäßige Audits, Regelkartenüberwachung), um sicherzustellen, dass erreichte Verbesserungen dauerhaft beibehalten werden und es keine Rückschritte zu alten Prozesszuständen gibt.

### CAP.M2S.040.050.030 – Share Best Practices (L3)

- **Capability Identifier:** `CAP.M2S.040.050.030`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Continuous Improvement Process (CIP) (`CAP.M2S.040.050`) / Manage Improvement Projects
- **Capability Level 3:** Share Best Practices
- **Description (short):** Capturing and distributing successful improvement initiatives and lessons learned.
- **Description (detailed):** Ensures that successful solutions and the insights gained from them are documented and shared throughout the company to foster a learning organization.
- **Description (German):** Stellt sicher, dass erfolgreiche Lösungen und die daraus gewonnenen Erkenntnisse dokumentiert und im gesamten Unternehmen geteilt werden, um eine lernende Organisation zu fördern.

---

## CAP.M2S.040.060 – Manage Improvement Projects (L2)

- **Capability Identifier:** `CAP.M2S.040.060`
- **Level:** L2
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Manage Improvement Projects
- **Description (short):** Managing the entire lifecycle of improvement projects, from idea to sustainable implementation.
- **Description (detailed):** Includes the management of larger, more complex improvement initiatives that are conducted as formal projects with their own budget, team, and timeline.
- **Description (German):** Umfasst das Management größerer, komplexerer Verbesserungsinitiativen, die als formelle Projekte mit eigenem Budget, Team und Zeitplan durchgeführt werden.

### CAP.M2S.040.060.010 – Calculate Value Contribution of Actions (L3)

- **Capability Identifier:** `CAP.M2S.040.060.010`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Manage Improvement Projects (`CAP.M2S.040.060`)
- **Capability Level 3:** Calculate Value Contribution of Actions
- **Description (short):** Measuring the monetary and non-monetary benefits of improvement actions.
- **Description (detailed):** Calculates the contribution of an implemented action or project to corporate goals (e.g., cost savings, productivity gains) using defined models (e.g., ROI calculation).
- **Description (German):** Berechnet den Beitrag einer implementierten Maßnahme oder eines Projekts zu Unternehmenszielen (z.B. Kosteneinsparungen, Produktivitätssteigerungen) unter Verwendung definierter Modelle (z.B. ROI-Berechnung).

### CAP.M2S.040.060.020 – Conduct Value Stream Mapping (L3)

- **Capability Identifier:** `CAP.M2S.040.060.020`
- **Level:** L3
- **Capability Level 1:** Performance Management (`CAP.M2S.040`)
- **Capability Level 2:** Manage Improvement Projects (`CAP.M2S.040.060`)
- **Capability Level 3:** Conduct Value Stream Mapping
- **Description (short):** Applying the value stream method to analyze and optimize the entire production flow.
- **Description (detailed):** Supports the recording, analysis, and design of value streams to identify and eliminate waste in the entire process (material and information flow).
- **Description (German):** Unterstützt die Aufzeichnung, Analyse und Gestaltung von Wertströmen, um Verschwendung im gesamten Prozess (Material- und Informationsfluss) zu identifizieren und zu eliminieren.

---

# CAP.M2S.050 – Energy Management (L1)

- **Capability Identifier:** `CAP.M2S.050`
- **Level:** L1
- **Capability Level 1:** Energy Management
- **Leitmotiv / Rolle:** Strategic Loop - Analyze & Improve (ESG/Costs): We analyze aggregate resource consumption and become more efficient across the board
- **Description (short):** Systematically measuring, analyzing, and optimizing energy consumption to reduce costs and improve sustainability in manufacturing.
- **Description (detailed):** Encompasses the complete Plan-Do-Check-Act (PDCA) cycle for energy usage, aligned with standards like ISO 50001. This includes collecting energy data, identifying significant energy users (SEUs), setting targets, implementing energy-saving measures, and verifying results to achieve continuous improvement in energy performance and support corporate ESG goals.
- **Description (German):** Umfasst den vollständigen Plan-Do-Check-Act (PDCA)-Zyklus für Energieverbrauch, abgestimmt auf Standards wie ISO 50001. Dies umfasst das Sammeln von Energiedaten, die Identifikation bedeutender Energieverbraucher (SEUs), das Setzen von Zielen, die Implementierung energiesparender Maßnahmen und die Überprüfung der Ergebnisse, um kontinuierliche Verbesserung der Energieleistung zu erreichen und Unternehmens-ESG-Ziele zu unterstützen.

---

## CAP.M2S.050.010 – Energy Data Monitoring (L2)

- **Capability Identifier:** `CAP.M2S.050.010`
- **Level:** L2
- **Capability Level 1:** Energy Management (`CAP.M2S.050`)
- **Capability Level 2:** Energy Data Monitoring
- **Description (short):** Real-time tracking and visualization of energy consumption and related parameters.
- **Description (detailed):** Focuses on the continuous collection and visualization of energy data (e.g., kWh, gas flow, compressed air usage) from meters and sub-meters on the shop floor. Provides live dashboards to make energy consumption transparent for operators and managers, enabling immediate awareness of usage patterns and anomalies.
- **Description (German):** Konzentriert sich auf die kontinuierliche Sammlung und Visualisierung von Energiedaten (z.B. kWh, Gasfluss, Druckluftverbrauch) von Zählern und Unterzählern in der Produktion. Bietet Live-Dashboards, um den Energieverbrauch für Bediener und Manager transparent zu machen und ermöglicht sofortiges Bewusstsein für Verbrauchsmuster und Anomalien.

### CAP.M2S.050.010.010 – Monitor Energy Consumption (L3)

- **Capability Identifier:** `CAP.M2S.050.010.010`
- **Level:** L3
- **Capability Level 1:** Energy Management (`CAP.M2S.050`)
- **Capability Level 2:** Energy Data Monitoring (`CAP.M2S.050.010`)
- **Capability Level 3:** Monitor Energy Consumption
- **Description (short):** Tracking energy consumption of individual assets and processes in real-time.
- **Description (detailed):** Implements the technical collection and live visualization of energy usage for specific equipment, lines, or significant energy users (SEUs). This allows for direct attribution of consumption and identification of idle-state waste or peak loads.
- **Description (German):** Implementiert die technische Sammlung und Live-Visualisierung des Energieverbrauchs für spezifische Ausrüstung, Linien oder bedeutende Energieverbraucher (SEUs). Dies ermöglicht die direkte Zuordnung des Verbrauchs und Identifikation von Leerlaufverschwendung oder Spitzenlasten.

### CAP.M2S.050.010.020 – Analyze Energy Efficiency (L3)

- **Capability Identifier:** `CAP.M2S.050.010.020`
- **Level:** L3
- **Capability Level 1:** Energy Management (`CAP.M2S.050`)
- **Capability Level 2:** Energy Data Monitoring (`CAP.M2S.050.010`)
- **Capability Level 3:** Analyze Energy Efficiency
- **Description (short):** Analyzing energy data to identify and quantify potential savings.
- **Description (detailed):** Involves the application of analytical methods to historical energy data to calculate energy performance indicators (EnPIs), correlate energy usage with production output (e.g., kWh/unit), and identify the largest opportunities for energy savings and process optimization.
- **Description (German):** Beinhaltet die Anwendung analytischer Methoden auf historische Energiedaten zur Berechnung von Energieleistungsindikatoren (EnPIs), Korrelation des Energieverbrauchs mit Produktionsausstoß (z.B. kWh/Einheit) und Identifikation der größten Möglichkeiten für Energieeinsparungen und Prozessoptimierung.

---

# CAP.M2S.060 – Task Management (L1)

- **Capability Identifier:** `CAP.M2S.060`
- **Level:** L1
- **Capability Level 1:** Task Management
- **Leitmotiv / Rolle:** Support: We manage the implementation of all measures that have been decided upon
- **Description (short):** Systematically creating, assigning, tracking, and documenting tasks that result from operational processes and improvement initiatives.
- **Description (detailed):** Provides a central platform to efficiently manage all arising work items (e.g., from deviations, maintenance plans, CIP actions) and to make their completion transparent and traceable.
- **Description (German):** Bietet eine zentrale Plattform zur effizienten Verwaltung aller anfallenden Arbeitsaufgaben (z.B. aus Abweichungen, Wartungsplänen, CIP-Aktionen) und macht deren Abschluss transparent und nachverfolgbar.

---

## CAP.M2S.060.010 – Task Control (L2)

- **Capability Identifier:** `CAP.M2S.060.010`
- **Level:** L2
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control
- **Description (short):** Managing the lifecycle of individual tasks from creation to completion.
- **Description (detailed):** Includes the creation, prioritization, assignment, status tracking, and archiving of tasks.
- **Description (German):** Umfasst die Erstellung, Priorisierung, Zuweisung, Statusverfolgung und Archivierung von Aufgaben.

### CAP.M2S.060.010.010 – Create and Assign Tasks (L3)

- **Capability Identifier:** `CAP.M2S.060.010.010`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control (`CAP.M2S.060.010`)
- **Capability Level 3:** Create and Assign Tasks
- **Description (short):** Creating new tasks and assigning them to responsible individuals or teams.
- **Description (detailed):** Enables the creation of a new task (manually or automatically from another process, e.g., deviation) and its assignment to an assignee with clear responsibilities.
- **Description (German):** Ermöglicht die Erstellung einer neuen Aufgabe (manuell oder automatisch aus einem anderen Prozess, z.B. Abweichung) und deren Zuweisung an einen Verantwortlichen mit klaren Zuständigkeiten.

### CAP.M2S.060.010.020 – Set Due Dates and Priorities (L3)

- **Capability Identifier:** `CAP.M2S.060.010.020`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control (`CAP.M2S.060.010`)
- **Capability Level 3:** Set Due Dates and Priorities
- **Description (short):** Setting deadlines and priorities for tasks to control the order of execution.
- **Description (detailed):** Allows for the definition of due dates and the classification of a task's importance/urgency to guide its processing.
- **Description (German):** Ermöglicht die Definition von Fälligkeitsterminen und die Klassifizierung der Wichtigkeit/Dringlichkeit einer Aufgabe zur Steuerung ihrer Bearbeitung.

### CAP.M2S.060.010.030 – Add Checklists and Attachments (L3)

- **Capability Identifier:** `CAP.M2S.060.010.030`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control (`CAP.M2S.060.010`)
- **Capability Level 3:** Add Checklists and Attachments
- **Description (short):** Adding detailed work instructions (checklists) and documents to a task.
- **Description (detailed):** Allows a task to be enriched with additional information such as standard operating procedures (SOPs), photos, or checklists to ensure correct execution.
- **Description (German):** Ermöglicht es, eine Aufgabe mit zusätzlichen Informationen wie Standardarbeitsanweisungen (SOPs), Fotos oder Checklisten anzureichern, um korrekte Ausführung sicherzustellen.

### CAP.M2S.060.010.040 – Track Progress and Status (L3)

- **Capability Identifier:** `CAP.M2S.060.010.040`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control (`CAP.M2S.060.010`)
- **Capability Level 3:** Track Progress and Status
- **Description (short):** Tracking the processing status and progress of tasks.
- **Description (detailed):** Allows all stakeholders to see the current status of a task (e.g., 'open', 'in progress', 'done') in real-time and monitor its progress.
- **Description (German):** Ermöglicht es allen Beteiligten, den aktuellen Status einer Aufgabe (z.B. 'offen', 'in Bearbeitung', 'erledigt') in Echtzeit zu sehen und ihren Fortschritt zu überwachen.

### CAP.M2S.060.010.050 – Archive Tasks (L3)

- **Capability Identifier:** `CAP.M2S.060.010.050`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task Control (`CAP.M2S.060.010`)
- **Capability Level 3:** Archive Tasks
- **Description (short):** Archiving completed tasks to ensure traceability.
- **Description (detailed):** Moves completed tasks to an archive to maintain the clarity of active task lists while keeping the data available for audits and historical analysis.
- **Description (German):** Verschiebt abgeschlossene Aufgaben in ein Archiv, um die Übersichtlichkeit aktiver Aufgabenlisten zu erhalten, während die Daten für Audits und historische Analysen verfügbar bleiben.

---

## CAP.M2S.060.020 – Task-Related Collaboration (L2)

- **Capability Identifier:** `CAP.M2S.060.020`
- **Level:** L2
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task-Related Collaboration
- **Description (short):** Supporting communication and cooperation among teams directly in the context of a task.
- **Description (detailed):** Fosters collaboration by bundling all relevant communication and information flows directly with the task, which increases efficiency and minimizes information loss.
- **Description (German):** Fördert die Zusammenarbeit, indem alle relevanten Kommunikations- und Informationsflüsse direkt mit der Aufgabe gebündelt werden, was die Effizienz steigert und Informationsverluste minimiert.

### CAP.M2S.060.020.010 – Share Plans and Tasks (L3)

- **Capability Identifier:** `CAP.M2S.060.020.010`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task-Related Collaboration (`CAP.M2S.060.020`)
- **Capability Level 3:** Share Plans and Tasks
- **Description (short):** Sharing task lists and plans with team members to promote transparency.
- **Description (detailed):** Makes it possible to make tasks or entire task packages visible to specific teams or user groups to foster a common understanding and shared ownership.
- **Description (German):** Ermöglicht es, Aufgaben oder ganze Aufgabenpakete für spezifische Teams oder Benutzergruppen sichtbar zu machen, um gemeinsames Verständnis und geteilte Verantwortung zu fördern.

### CAP.M2S.060.020.020 – Comment within Tasks (L3)

- **Capability Identifier:** `CAP.M2S.060.020.020`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task-Related Collaboration (`CAP.M2S.060.020`)
- **Capability Level 3:** Comment within Tasks
- **Description (short):** Holding discussions and leaving comments directly in the context of a task.
- **Description (detailed):** Provides a comment and discussion function within each task to traceably document communication and facilitate exchange.
- **Description (German):** Bietet eine Kommentar- und Diskussionsfunktion innerhalb jeder Aufgabe, um Kommunikation nachvollziehbar zu dokumentieren und Austausch zu erleichtern.

### CAP.M2S.060.020.030 – Send Notifications and Reminders (L3)

- **Capability Identifier:** `CAP.M2S.060.020.030`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task-Related Collaboration (`CAP.M2S.060.020`)
- **Capability Level 3:** Send Notifications and Reminders
- **Description (short):** Automatically sending notifications about status changes and reminders for due dates.
- **Description (detailed):** Proactively informs users about relevant events (e.g., new task assigned, due date approaching, comment added) to shorten response times.
- **Description (German):** Informiert Benutzer proaktiv über relevante Ereignisse (z.B. neue Aufgabe zugewiesen, Fälligkeitstermin nähert sich, Kommentar hinzugefügt), um Reaktionszeiten zu verkürzen.

### CAP.M2S.060.020.040 – Visualize Tasks (L3)

- **Capability Identifier:** `CAP.M2S.060.020.040`
- **Level:** L3
- **Capability Level 1:** Task Management (`CAP.M2S.060`)
- **Capability Level 2:** Task-Related Collaboration (`CAP.M2S.060.020`)
- **Capability Level 3:** Visualize Tasks
- **Description (short):** Displaying tasks and their status in visual formats like Kanban boards or lists.
- **Description (detailed):** Offers different views (e.g., Kanban board, list, calendar) of the tasks to visually manage the workflow and quickly identify bottlenecks.
- **Description (German):** Bietet verschiedene Ansichten (z.B. Kanban-Board, Liste, Kalender) der Aufgaben, um den Workflow visuell zu verwalten und Engpässe schnell zu identifizieren.
