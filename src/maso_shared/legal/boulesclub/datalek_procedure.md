# Datalek-procedure (Data Breach Response Plan)

**MaSolution B.V.**  
**Platform**: MaSolution Platform  
**Versie**: 1.0  
**Datum**: 20 december 2024  
**Status**: Actief  
**Laatst bijgewerkt**: 20 december 2024

---

## 1. INLEIDING

### 1.1 Doel van deze procedure

Deze procedure beschrijft de stappen die MaSolution B.V. neemt bij een **datalek** (data breach) waarbij persoonsgegevens zijn betrokken.

**Wettelijke basis**: GDPR Artikel 33 en 34
- **72-uur meldplicht** aan Autoriteit Persoonsgegevens (AP)
- **Zonder onredelijke vertraging** melding aan betrokkenen (indien hoog risico)

### 1.2 Definitie datalek

Een datalek is een **inbreuk op de beveiliging** die per ongeluk of op onrechtmatige wijze leidt tot:
- Vernietiging van persoonsgegevens
- Verlies van persoonsgegevens
- Wijziging van persoonsgegevens
- Ongeoorloofde verstrekking van persoonsgegevens
- Ongeoorloofde toegang tot persoonsgegevens

### 1.3 Voorbeelden van datalekken

**In scope** (wel datalek):
- ✅ Gestolen laptop met onversleutelde database backup
- ✅ SQL injection aanval op database
- ✅ Phishing waarbij admin credentials gestolen worden
- ✅ Ransomware die data versleutelt/steelt
- ✅ E-mail met klantgegevens naar verkeerd adres
- ✅ USB-stick met gezondheidsgegevens kwijt
- ✅ Employee die data lekt (insider threat)
- ✅ Data breach bij subverwerker (Render, AWS, Twilio)

**Niet in scope** (geen datalek):
- ❌ Gebruiker vergeet eigen wachtwoord
- ❌ Fout in code zonder data exposure
- ❌ Server downtime zonder data loss
- ❌ Performance issues

---

## 2. INCIDENT RESPONSE TEAM

### 2.1 Rollen en verantwoordelijkheden

| Rol | Persoon | Verantwoordelijkheid | Contact |
|-----|---------|----------------------|---------|
| **Incident Commander** | [CTO/Tech Lead] | Coördineert respons, maakt beslissingen | [MOBIEL] |
| **Technical Lead** | [Lead Developer] | Onderzoekt technische oorzaak, mitigation | [MOBIEL] |
| **Privacy Officer** | [Privacy Contact] | AP melding, betrokken notificatie, legal | [MOBIEL] |
| **Communication Lead** | [CEO/Marketing] | Externe communicatie, PR, klantcommunicatie | [MOBIEL] |
| **Legal Counsel** | [Advocaat - extern] | Juridisch advies, aansprakelijkheid | [E-MAIL] |

### 2.2 Escalatie

**24/7 bereikbaarheid**:
- **Incident hotline**: [TELEFOONNUMMER INVULLEN]
- **WhatsApp groep**: "MaSolution Security Incidents"
- **E-mail**: security@masolution.nl

---

## 3. RESPONS FASES

### FASE 1: DETECTIE & EERSTE RESPONS (0-1 uur)

#### 3.1 Detectie bronnen

Datalekken kunnen worden ontdekt via:
- ✅ Security monitoring alerts (Render, Sentry)
- ✅ Melding van gebruiker/klant
- ✅ Audit log anomalieën
- ✅ Melding van subverwerker (AWS, Twilio, etc.)
- ✅ Media/social media berichten
- ✅ Internal discovery (medewerker ziet iets verdachts)

#### 3.2 Eerste acties (binnen 1 uur)

1. **Log het incident**:
   ```
   Datum/tijd: [TIMESTAMP]
   Ontdekt door: [NAAM/SYSTEEM]
   Eerste waarneming: [BESCHRIJVING]
   Geschatte impact: [LAAG/MIDDEL/HOOG/KRITIEK]
   ```

2. **Activeer Incident Response Team**:
   - Bel/app Incident Commander
   - Start WhatsApp groep chat "DATALEK [DATUM]"
   - Noteer wie beschikbaar is

3. **Eerste containment** (indien mogelijk):
   - Sluit gehackte account(s) af
   - Blokkeer IP-adressen
   - Disconnect compromised servers
   - **Niet**: Database uitschakelen (kan bewijs wissen)

4. **Bewaar bewijs**:
   - Screenshot error messages
   - Export relevante logs
   - Noteer tijdlijn van events
   - **Niet**: Systemen rebooten (kan bewijs wissen)

---

### FASE 2: ASSESSMENT & CONTAINMENT (1-8 uur)

#### 3.3 Impact assessment vragen

**Beantwoord deze vragen** (urgentie: binnen 4 uur):

1. **Welke persoonsgegevens zijn gelekt?**
   - [ ] Naam, e-mail, telefoonnummer (reguliere PII)
   - [ ] Wachtwoorden (gehashed of plaintext?)
   - [ ] Gezondheidsgegevens (allergieën, dieetwensen) - **HOOG RISICO**
   - [ ] Financiële gegevens (betaaldata)
   - [ ] E-mail inhoud
   - [ ] Call recordings/transcripts

2. **Hoeveel betrokkenen?**
   - [ ] < 100 personen
   - [ ] 100-1000 personen
   - [ ] 1000-10.000 personen
   - [ ] > 10.000 personen (grootschalig)

3. **Wat is de oorzaak?**
   - [ ] Hacking/cyberaanval
   - [ ] Menselijke fout (verkeerde e-mail, USB kwijt)
   - [ ] Insider threat (opzettelijk)
   - [ ] Subverwerker breach (Render, AWS, etc.)
   - [ ] Ransomware
   - [ ] Phishing

4. **Zijn gegevens versleuteld?**
   - [ ] Ja, at-rest encrypted (database, backups)
   - [ ] Ja, in-transit encrypted (TLS)
   - [ ] Nee, plaintext

5. **Zijn gegevens openbaar geworden?**
   - [ ] Nee, alleen intern toegankelijk
   - [ ] Ja, op internet gepubliceerd
   - [ ] Ja, verkocht op dark web
   - [ ] Onbekend

#### 3.4 Risico-inschatting (AP criteria)

**Hoog risico** (melding betrokkenen verplicht) als:
- ✅ Gezondheidsgegevens gelekt
- ✅ Financiële gegevens gelekt
- ✅ Discriminatie mogelijk (bijv. politieke overtuiging)
- ✅ Identiteitsfraude risico (BSN, paspoort)
- ✅ Fysiek gevaar (bijv. adres van bedreigd persoon)
- ✅ Grote financiële schade mogelijk
- ✅ Reputatieschade

**Laag risico** (geen melding betrokkenen nodig) als:
- ✅ Data was al versleuteld (niet leesbaar)
- ✅ Beperkte dataset (< 100 personen, alleen naam/email)
- ✅ Snel hersteld (binnen 1 uur, geen verdere verspreiding)
- ✅ Geen gevoelige categorieën

#### 3.5 Containment maatregelen

**Technische acties**:
1. Wijzig alle admin wachtwoorden
2. Revoke API keys/tokens
3. Sluit kwetsbaarheden (patch, firewall rules)
4. Isoleer gecompromitteerde servers
5. Enable extra monitoring/alerting

**Communicatie**:
1. Inform klanten (indien hun data betrokken)
2. Intern memo (alle medewerkers alert)
3. Subverwerkers informeren (indien relevant)

---

### FASE 3: AP MELDING (binnen 72 uur na ontdekking)

#### 3.6 Meldplicht Autoriteit Persoonsgegevens

**Verplicht melden** binnen **72 uur** na ontdekking als:
- Datalek waarschijnlijk risico oplevert voor rechten en vrijheden van personen
- **Uitzondering**: Als risico onwaarschijnlijk is (bijv. versleutelde data)

#### 3.7 AP Melding proces

**Methode**: Online melding via [datalekken.autoriteitpersoonsgegevens.nl](https://datalekken.autoriteitpersoonsgegevens.nl)

**Benodigde informatie**:

1. **Organisatiegegevens**:
   - MaSolution B.V.
   - KVK: [INVULLEN]
   - Adres: [INVULLEN]
   - Contact: privacy@masolution.nl
   - Telefoonnummer: [INVULLEN]

2. **Aard van datalek**:
   - Datum/tijd ontdekking
   - Datum/tijd incident (geschat)
   - Type incident (hacking, fout, verlies, etc.)
   - Oorzaak (indien bekend)

3. **Categorieën betrokkenen**:
   - Platform gebruikers (zakelijk)
   - Gasten (booking customers)
   - Prospects
   - Aantal (bij benadering)

4. **Categorieën persoonsgegevens**:
   - Identificatiegegevens (naam, email, telefoon)
   - Gezondheidsgegevens (allergieën) - **EXTRA GEVOELIG**
   - Communicatiegegevens (emails, call logs)
   - Financiële gegevens (indien van toepassing)

5. **Waarschijnlijke gevolgen**:
   - Identiteitsfraude risico
   - Reputatieschade
   - Discriminatie
   - Financiële schade
   - Fysiek gevaar

6. **Genomen maatregelen**:
   - Containment (kwetsbaarheid gedicht)
   - Mitigatie (wachtwoord reset, monitoring)
   - Betrokken notificatie (indien gedaan)

7. **Contactpersoon**:
   - Naam: [PRIVACY OFFICER]
   - Functie: Privacy Contact / DPO
   - E-mail: privacy@masolution.nl
   - Telefoon: [INVULLEN]

#### 3.8 Gefaseerde melding

**Als volledige informatie niet binnen 72 uur beschikbaar is**:
1. **Eerste melding** (binnen 72u): Basis info + "onderzoek loopt"
2. **Aanvullende melding** (binnen 2 weken): Volledige details

---

### FASE 4: BETROKKEN NOTIFICATIE (indien hoog risico)

#### 3.9 Wanneer betrokkenen informeren?

**Verplicht** als:
- ✅ Hoog risico voor rechten en vrijheden
- ✅ Gezondheidsgegevens gelekt
- ✅ Onversleutelde data gelekt
- ✅ Identiteitsfraude mogelijk

**Niet verplicht** als:
- Technische maatregelen maken data onleesbaar (versleuteling)
- Maatregelen genomen die hoog risico wegnemen (bijv. alle wachtwoorden gereset)
- Disproportionele inspanning (bijv. 10.000+ personen, contactgegevens onbekend) - dan publieke mededeling

#### 3.10 Betrokken notificatie template

**E-mail template**: `/docs/legal/templates/datalek_notificatie_template.md`

**Verplichte inhoud**:
1. **Wat is er gebeurd?**
   - Duidelijke, niet-technische uitleg
   - Datum incident
   
2. **Welke gegevens zijn gelekt?**
   - Specifieke categorieën (naam, email, allergieën, etc.)
   - Aantal betrokkenen
   
3. **Wat zijn de mogelijke gevolgen?**
   - Identiteitsfraude, phishing, etc.
   - Realistisch, niet overdrijven of bagatelliseren
   
4. **Wat hebben wij gedaan?**
   - Containment maatregelen
   - Verbetering van beveiliging
   - AP gemeld
   
5. **Wat kunt u doen?**
   - Wachtwoord wijzigen
   - Alert zijn op phishing
   - Monitor bankrekening (indien financieel)
   
6. **Contact**:
   - privacy@masolution.nl
   - Telefoonnummer voor vragen

**Verzendmethode**:
- E-mail (primair)
- In-app notificatie (secundair)
- Publieke mededeling op website (indien > 10.000 betrokkenen)

---

### FASE 5: POST-INCIDENT REVIEW (binnen 2 weken)

#### 3.11 Root Cause Analysis

**Beantwoord**:
1. Wat was de **root cause**?
2. Waarom **detecteerden** we het niet eerder?
3. Welke **preventieve maatregelen** hadden het kunnen voorkomen?
4. Wat ging **goed** in de response?
5. Wat ging **fout** in de response?

#### 3.12 Correctieve maatregelen

**Actieplan**:
- [ ] Technische fixes (patch, firewall rules, code review)
- [ ] Proces verbeteringen (access review, training)
- [ ] Monitoring uitbreidingen (extra alerts, log retention)
- [ ] Documentatie updates (runbooks, procedures)

**Owner**: [NAAM]  
**Deadline**: [DATUM]

#### 3.13 Documentatie

**Bewaar**:
- Incident timeline (wat, wanneer, door wie)
- AP melding bevestiging
- Betrokken notificatie teksten
- Audit logs
- RCA document
- Actieplan

**Locatie**: `/docs/legal/incidents/[JAAR]/incident_[DATUM]_[TYPE].md`

**Bewaartermijn**: 3 jaar (bewijs van compliance)

---

## 4. COMMUNICATIE PLAN

### 4.1 Interne communicatie

**Wie informeren**:
- Alle medewerkers (binnen 4 uur na ontdekking)
- Board of Directors (indien grote impact)
- Investors (indien grote impact)

**Kanalen**:
- Slack #security-incidents (of specifiek incident channel)
- Email naar all@masolution.nl
- All-hands meeting (indien ernstig)

**Template**: "Er is een security incident. We onderzoeken. Meer info volgt. Stel geen vragen extern."

### 4.2 Externe communicatie

**Media/PR** (alleen indien publiek bekend):
- Bereid persbericht voor (met Legal Counsel)
- Social media statement
- FAQ voor customer support team

**Klanten** (indien hun data betrokken):
- Persoonlijke e-mail van CEO/CTO
- Dedicated support hotline
- FAQ pagina op website

---

## 5. PREVENTIE & VOORBEREIDING

### 5.1 Preventieve maatregelen (uit DPIA)

**Technisch**:
- ✅ Database encryptie at-rest (Render)
- ✅ TLS 1.3 voor data in-transit
- ✅ RBAC + MFA voor admin accounts
- ✅ Audit logging (1 jaar retention)
- ✅ Prepared statements (SQL injection preventie)
- ✅ Dependency scanning (automated updates)
- ✅ OpenAI API: Geen opt-in voor model training (DPA compliant)

**Organisatorisch**:
- ✅ Privacy training voor medewerkers (jaarlijks)
- ✅ Access review (quarterly)
- ✅ Penetration testing (jaarlijks)
- ✅ Incident response drill (jaarlijks)

### 5.2 Incident response drill

**Jaarlijks testen** (Q1):
- Simuleer datalek scenario
- Test communicatie (team bereikbaar?)
- Test AP melding proces (tot aan submit, niet echt versturen)
- Test betrokken notificatie (template werkt?)
- Review tijdlijn (haalden we 72u deadline?)

**Debrief** na drill:
- Wat ging goed?
- Wat ging fout?
- Updates nodig aan deze procedure?

---

## 6. CONTACTGEGEVENS

### 6.1 Autoriteit Persoonsgegevens

**Melding datalek**:  
Website: [datalekken.autoriteitpersoonsgegevens.nl](https://datalekken.autoriteitpersoonsgegevens.nl)  
Telefoonnummer: 0900 - 200 12 01 (€ 0,10 per minuut)  
E-mail: info@autoriteitpersoonsgegevens.nl

**Openingstijden**:  
Maandag t/m vrijdag: 10:00 - 16:00 uur

### 6.2 Subverwerkers (incident contact)

| Subverwerker | Security Contact | Response tijd |
|--------------|------------------|---------------|
| **Render** | support@render.com | 24u (Enterprise SLA) |
| **AWS** | aws-security@amazon.com | 24u |
| **Twilio** | security@twilio.com | 24u |
| **OpenAI** | security@openai.com | 48u |

### 6.3 MaSolution Incident Response Team

| Rol | Naam | E-mail | Mobiel |
|-----|------|--------|--------|
| Incident Commander | [INVULLEN] | [INVULLEN] | [INVULLEN] |
| Technical Lead | [INVULLEN] | [INVULLEN] | [INVULLEN] |
| Privacy Officer | [INVULLEN] | privacy@masolution.nl | [INVULLEN] |
| Communication Lead | [INVULLEN] | [INVULLEN] | [INVULLEN] |

---

## 7. APPENDIX

### 7.1 Checklist printversie

**FASE 1 (0-1u):**
- [ ] Log incident (datum/tijd, omschrijving)
- [ ] Activeer Incident Response Team
- [ ] Eerste containment (sluit accounts, blokkeer IPs)
- [ ] Bewaar bewijs (logs, screenshots)

**FASE 2 (1-8u):**
- [ ] Impact assessment (welke data, hoeveel personen?)
- [ ] Risico-inschatting (hoog/laag risico?)
- [ ] Containment maatregelen (patch, wachtwoord reset)

**FASE 3 (binnen 72u):**
- [ ] AP melding indienen via datalekken.autoriteitpersoonsgegevens.nl
- [ ] Bevestiging ontvangen van AP

**FASE 4 (indien hoog risico):**
- [ ] Betrokken notificatie voorbereiden
- [ ] Verzenden via email/in-app
- [ ] FAQ voor support team

**FASE 5 (binnen 2 weken):**
- [ ] Root Cause Analysis
- [ ] Correctieve maatregelen plan
- [ ] Documentatie archiveren

### 7.2 Referenties

- **GDPR Artikel 33**: Melding bij de toezichthoudende autoriteit
- **GDPR Artikel 34**: Mededeling van inbreuk aan betrokkene
- **AP Handleiding datalekken**: https://autoriteitpersoonsgegevens.nl/nl/onderwerpen/beveiliging/meldplicht-datalekken

---

**Einde Datalek-procedure**

**Versie**: 1.0  
**Datum**: 20 december 2024  
**Volgende Review**: 20 december 2025  
**Jaarlijkse drill**: Q1 2025
