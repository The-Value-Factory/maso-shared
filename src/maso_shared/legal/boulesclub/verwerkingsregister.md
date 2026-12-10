# Verwerkingsregister (Register van Verwerkingsactiviteiten)

**MaSolution B.V.**  
**Versie**: 1.0  
**Datum**: 20 december 2024  
**Status**: Concept  
**Laatst bijgewerkt**: 20 december 2024

---

## Inleiding

Dit verwerkingsregister is opgesteld conform artikel 30 van de Algemene Verordening Gegevensbescherming (AVG). Het bevat een overzicht van alle verwerkingsactiviteiten waarbij MaSolution B.V. persoonsgegevens verwerkt.

**Verwantwoordelijke**:  
MaSolution B.V.  
KVK: [INVULLEN]  
BTW: [INVULLEN]  
Adres: [INVULLEN]  
E-mail: privacy@masolution.nl  
Telefoon: [INVULLEN]

**Functionaris Gegevensbescherming (FG)**: Niet verplicht aangesteld (< 250 medewerkers en geen grootschalige verwerking bijzondere persoonsgegevens als kernactiviteit).

---

## Verwerkingsactiviteit 1: Platform Gebruikersbeheer

### 1.1 Doel van de verwerking
- Aanmaken en beheren van gebruikersaccounts voor het MaSolution Platform
- Authenticatie en autorisatie van gebruikers
- Communicatie met gebruikers over hun account
- Beveiliging en fraudepreventie

### 1.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst (artikel 6 lid 1 sub b AVG) - serviceovereenkomst met gebruiker
- **Secundair**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - beveiliging en fraudepreventie

### 1.3 Categorieën van betrokkenen
- Geregistreerde gebruikers van het MaSolution Platform (zakelijke gebruikers)
- Organisatiebeheerders
- Medewerkers van klantorganisaties

### 1.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres
- **Accountgegevens**: gebruikersnaam, wachtwoord (gehashed), telefoonnummer, profielfoto
- **Authenticatiegegevens**: OAuth tokens (Google/Microsoft), sessie-informatie
- **Technische gegevens**: IP-adres, browser, device type, laatste login timestamp
- **Organisatiegegevens**: organisatie naam, rol binnen organisatie

### 1.5 Categorieën van ontvangers
- **Intern**: Platform administrators (alleen bij support verzoeken)
- **Extern**:
  - Render.com (hosting)
  - AWS S3 (opslag profielfoto's)
  - Google OAuth (authenticatie)
  - Microsoft OAuth (authenticatie)

### 1.6 Doorgifte naar derde landen
- AWS S3: Mogelijk doorgifte naar VS (AWS Standard Contractual Clauses)
- Google OAuth: Mogelijk doorgifte naar VS (Google Standard Contractual Clauses)
- Microsoft OAuth: Mogelijk doorgifte naar VS (Microsoft Standard Contractual Clauses)
- Waarborgen: Standard Contractual Clauses (SCC's) volgens EU Commissie

### 1.7 Bewaartermijn
- **Actieve accounts**: Zolang account actief is
- **Verwijderde accounts**: Volledige verwijdering binnen 30 dagen na verwijderverzoek
- **Audit logs**: 1 jaar

### 1.8 Technische en organisatorische maatregelen
- Wachtwoorden gehashed met bcrypt (workfactor 12)
- OAuth 2.0 tokens geëncrypteerd in database
- TLS/SSL encryptie voor data in transit
- Database encryptie at rest (Render.com)
- Role-based access control (RBAC)
- Tweefactorauthenticatie (optioneel/verplicht voor admins)
- Audit logging van toegang en wijzigingen
- Automatische sessie-expiratie na inactiviteit

---

## Verwerkingsactiviteit 2: Boekings- en Reserveringsbeheer

### 2.1 Doel van de verwerking
- Beheren van boekingen en reserveringen voor klanten van onze gebruikers
- Communicatie over reserveringen
- Analyse van boekingspatronen (geanonimiseerd)
- Administratieve doeleinden

### 2.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst (artikel 6 lid 1 sub b AVG) - reserveringsovereenkomst tussen gebruiker en gast
- **Secundair**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - business intelligence (geanonimiseerd na 6 maanden)
- **Gezondheidsgegevens**: Expliciete toestemming (artikel 9 lid 2 sub a AVG) - voor allergieën en dieetwensen

### 2.3 Categorieën van betrokkenen
- Gasten/klanten die een reservering maken via het platform
- Walk-in gasten (fysiek aanwezig zonder voorafgaande reservering)

### 2.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres, telefoonnummer
- **Boekingsgegevens**: datum, tijd, aantal personen, tafel/resource nummer, status
- **Gezondheidsgegevens** (BIJZONDERE CATEGORIE - art. 9 AVG): allergieën, dieetwensen (alleen met expliciete toestemming)
- **Opmerkingen**: vrije tekstveld voor speciale verzoeken
- **Technische gegevens**: IP-adres, bron (website/telefoon/walk-in)

### 2.5 Categorieën van ontvangers
- **Intern**: Organisatie-eigenaar van de boeking, toegewezen medewerkers
- **Extern**:
  - Render.com (hosting)
  - E-mailproviders (bevestigingsmails via SMTP)
  - Twilio (SMS notificaties - indien geactiveerd)

### 2.6 Doorgifte naar derde landen
- Render.com: Hosting in Frankfurt, Duitsland (EU)
- Twilio: Mogelijk doorgifte naar VS (Twilio Standard Contractual Clauses)

### 2.7 Bewaartermijn
- **PII-gegevens**: 6 maanden na boekingsdatum, daarna geanonimiseerd
- **Geanonimiseerde boekingsdata**: Onbeperkt (voor business intelligence)
- **Gezondheidsgegevens**: Verwijderd na 6 maanden (geen anonimisering)
- **Audit logs**: 1 jaar

### 2.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie voor data in transit
- Automatische anonimisering na 6 maanden (wekelijkse cron job)
- Database trigger: verhindert opslag gezondheidsgegevens zonder expliciete toestemming
- Role-based access control
- Audit logging van toegang en wijzigingen
- Expliciete consent checkbox in boekingsformulier voor gezondheidsgegevens

---

## Verwerkingsactiviteit 3: Gastprofielbeheer

### 3.1 Doel van de verwerking
- Opbouwen van gastprofielen voor terugkerende klanten
- Personalisatie van ervaring
- Voorkeur- en historietracking
- Marketingcommunicatie (met toestemming)

### 3.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst (artikel 6 lid 1 sub b AVG)
- **Marketing**: Toestemming (artikel 6 lid 1 sub a AVG) - opt-in via consent toggle

### 3.3 Categorieën van betrokkenen
- Terugkerende gasten die een profiel hebben

### 3.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres, telefoonnummer
- **Voorkeuren**: taalvoorkeur, favoriete tafel/locatie, communicatievoorkeur
- **Historische data**: aantal eerdere bezoeken, gemiddelde uitgave (geanonimiseerd na 2 jaar)
- **Marketing consent**: ja/nee, datum van toestemming
- **Technische gegevens**: aanmaakdatum, laatste wijziging

### 3.5 Categorieën van ontvangers
- **Intern**: Organisatie-eigenaar, toegewezen medewerkers
- **Extern**: Render.com (hosting)

### 3.6 Doorgifte naar derde landen
- Geen (Render.com hosting in Frankfurt, EU)

### 3.7 Bewaartermijn
- **Actieve profielen met recente activiteit**: 2 jaar na laatste boeking
- **Inactieve profielen**: Geanonimiseerd na 2 jaar zonder activiteit
- **Marketing consent**: Vervalt automatisch na 2 jaar (moet herbevestigd worden)

### 3.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Automatische anonimisering na 2 jaar inactiviteit (wekelijkse cron job)
- Role-based access control
- Audit logging
- Opt-in consent toggle voor marketing in UI

---

## Verwerkingsactiviteit 4: E-mailcommunicatie en Intelligente Inbox

### 4.1 Doel van de verwerking
- Beheren van e-mailcommunicatie tussen gebruikers en hun klanten
- Automatische classificatie en prioritering van e-mails
- AI-gestuurde voorstellen voor antwoorden
- Opslag van e-mailconversaties

### 4.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst (artikel 6 lid 1 sub b AVG) - e-mailbeheer als onderdeel van service
- **Secundair**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - verbetering van service via AI

### 4.3 Categorieën van betrokkenen
- Gebruikers van het platform
- E-mailafzenders (klanten, prospects, partners)

### 4.3 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres
- **Communicatie-inhoud**: e-mail body, onderwerp, attachments
- **Metadata**: verzonden/ontvangen timestamps, message ID, thread ID
- **AI-classificatie**: sentiment, prioriteit, categorie (berekend, niet opgeslagen als PII)
- **Technische gegevens**: IP-adres in e-mail headers

### 4.5 Categorieën van ontvangers
- **Intern**: Organisatie-eigenaar, toegewezen medewerkers
- **Extern**:
  - Render.com (hosting)
  - AWS S3 (opslag attachments)
  - OpenAI API (AI-analyse - ANONIEM)
  - E-mailproviders (SMTP voor verzenden)

### 4.6 Doorgifte naar derde landen
- AWS S3: Mogelijk VS (AWS SCC's)
- OpenAI: VS - alleen geanonimiseerde data (namen/adressen vervangen door placeholders)

### 4.7 Bewaartermijn
- **E-mails**: Zolang account actief is (gebruiker kan zelf verwijderen)
- **Attachments**: Zolang e-mail bestaat
- **Auto-reply templates**: Levensduur account (voorkomen duplicate sends)
- **AI training data**: Geanonimiseerd, onbeperkt

### 4.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Attachments versleuteld in S3 (SSE-S3)
- PII-verwijdering voor AI-analyse (regex-based anonimisering)
- Role-based access control
- Audit logging
- Geen training van custom models op PII

---

## Verwerkingsactiviteit 5: Voice AI en Gesprekstranscripties

### 5.1 Doel van de verwerking
- Automatische beantwoording van telefoontjes
- Transcriptie van gesprekken
- AI-training voor verbetering van spraakherkenning
- Analyse van klantinteracties

### 5.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst (artikel 6 lid 1 sub b AVG) - Voice AI als onderdeel van service
- **AI Training**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - verbetering van service via geanonimiseerde data

### 5.3 Categorieën van betrokkenen
- Bellers (klanten, prospects die bellen naar gebruikers)
- Gebruikers die gebeld worden

### 5.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam (uit gesprek), telefoonnummer (caller ID)
- **Gespreksinhoud**: audio-opname, transcriptie tekst
- **Metadata**: datum/tijd, duur, organisatie ID
- **Afgeleide data**: sentiment, intentie (berekend)

### 5.5 Categorieën van ontvangers
- **Intern**: Organisatie-eigenaar, toegewezen medewerkers
- **Extern**:
  - Render.com (hosting)
  - Twilio (telefoniediensten)
  - OpenAI Whisper API (transcriptie - ANONIEM)

### 5.6 Doorgifte naar derde landen
- Twilio: VS (Twilio SCC's)
- OpenAI: VS - alleen geanonimiseerde transcripties voor AI training

### 5.7 Bewaartermijn
- **PII-gegevens** (naam, telefoonnummer): 90 dagen, daarna geanonimiseerd
- **Geanonimiseerde transcripties**: Onbeperkt (voor AI training)
- **Audio-opnames**: 90 dagen, daarna verwijderd

### 5.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Automatische anonimisering na 90 dagen (wekelijkse cron job)
  - Telefoonnummer → `[PHONE]`
  - Namen → `[NAME]`
  - E-mailadressen → `[EMAIL]`
- Geanonimiseerde data gebruikt voor AI training (geen PII)
- Role-based access control
- Audit logging
- Informatieplicht: melding aan begin van gesprek

---

## Verwerkingsactiviteit 6: Offertemanagement

### 6.1 Doel van de verwerking
- Aanmaken en versturen van offertes aan klanten
- Opvolgen van offertes
- Analyse van conversieratio's

### 6.2 Rechtsgrondslag
- **Primair**: Uitvoering overeenkomst / precontractuele maatregelen (artikel 6 lid 1 sub b AVG)
- **Analyse**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - geanonimiseerd na 6 maanden

### 6.3 Categorieën van betrokkenen
- Prospects en klanten die een offerte ontvangen

### 6.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres, telefoonnummer, bedrijfsnaam
- **Offerte-inhoud**: producten/diensten, prijzen, voorwaarden
- **Status**: verstuurd, geopend, geaccepteerd, afgewezen
- **Metadata**: aanmaakdatum, vervaldatum, versienummer

### 6.5 Categorieën van ontvangers
- **Intern**: Organisatie-eigenaar, sales medewerkers
- **Extern**:
  - Render.com (hosting)
  - E-mailproviders (verzending via SMTP)
  - AWS S3 (PDF opslag)

### 6.6 Doorgifte naar derde landen
- AWS S3: Mogelijk VS (AWS SCC's)

### 6.7 Bewaartermijn
- **PII-gegevens**: 6 maanden na vervaldatum offerte, daarna geanonimiseerd
- **Geanonimiseerde offerte-data**: Onbeperkt (conversie-analyse)

### 6.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- PDF's versleuteld in S3
- Automatische anonimisering na 6 maanden (wekelijkse cron job)
- Role-based access control
- Audit logging

---

## Verwerkingsactiviteit 7: Audit Logging

### 7.1 Doel van de verwerking
- Beveiliging en fraudepreventie
- Compliance met AVG (aantonen naleving)
- Onderzoek bij security incidents
- Accountability

### 7.2 Rechtsgrondslag
- **Primair**: Gerechtvaardigd belang (artikel 6 lid 1 sub f AVG) - beveiliging en compliance
- **Secundair**: Wettelijke verplichting (artikel 6 lid 1 sub c AVG) - accountability onder AVG

### 7.3 Categorieën van betrokkenen
- Gebruikers van het platform
- Administrators

### 7.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: user ID, e-mailadres, naam
- **Actie-informatie**: actie type, entiteit type, entiteit ID, oude waarde, nieuwe waarde
- **Technische gegevens**: IP-adres, timestamp, user agent

### 7.5 Categorieën van ontvangers
- **Intern**: Platform administrators (alleen bij security onderzoek)
- **Extern**: Render.com (hosting)

### 7.6 Doorgifte naar derde landen
- Geen (Render.com hosting in Frankfurt, EU)

### 7.7 Bewaartermijn
- **Audit logs**: 1 jaar, daarna verwijderd

### 7.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Strikte toegangscontrole (alleen admins)
- Immutable logs (write-only)
- Automatische cleanup na 1 jaar (maandelijkse cron job)

---

## Verwerkingsactiviteit 8: Privacy Verzoeken (AVG Rechten)

### 8.1 Doel van de verwerking
- Afhandelen van betrokkenenrechten onder AVG:
  - Recht op inzage (art. 15)
  - Recht op rectificatie (art. 16)
  - Recht op verwijdering (art. 17)
  - Recht op dataportabiliteit (art. 20)

### 8.2 Rechtsgrondslag
- **Wettelijke verplichting** (artikel 6 lid 1 sub c AVG) - nakomen AVG verplichtingen

### 8.3 Categorieën van betrokkenen
- Gebruikers van het platform
- Gasten die privacy verzoek indienen

### 8.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres (voor verificatie)
- **Verzoek-informatie**: type verzoek, datum, status, toelichting
- **Verwerker-informatie**: toegewezen admin, afhandelingstijd

### 8.5 Categorieën van ontvangers
- **Intern**: Privacy administrators, platform administrators
- **Extern**: Render.com (hosting), e-mailprovider (communicatie)

### 8.6 Doorgifte naar derde landen
- Geen (tenzij data-export naar betrokkene in derde land)

### 8.7 Bewaartermijn
- **Privacy verzoek record**: 3 jaar (bewijs van naleving)
- **Geëxporteerde data**: Verwijderd na 30 dagen (indien niet gedownload)

### 8.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Multi-factor verificatie voor privacy verzoeken
- Geautomatiseerde data-export (ZIP met alle persoonsgegevens)
- 30-dagen grace periode voor account verwijdering
- Audit logging van alle verzoeken
- Template e-mails voor communicatie

---

## Verwerkingsactiviteit 9: Marketing en Nieuwsbrieven

### 9.1 Doel van de verwerking
- Versturen van nieuwsbrieven (indien opt-in)
- Productaankondigingen
- Promoties en aanbiedingen

### 9.2 Rechtsgrondslag
- **Toestemming** (artikel 6 lid 1 sub a AVG) - opt-in via consent toggle

### 9.3 Categorieën van betrokkenen
- Gebruikers die expliciet hebben ingestemd met marketing
- Gasten die expliciet hebben ingestemd met marketing

### 9.4 Categorieën van persoonsgegevens
- **Identificatiegegevens**: naam, e-mailadres
- **Consent-informatie**: datum van toestemming, herkomst (registratie, gastprofiel)
- **Interactiegegevens**: open rate, click rate (geanonimiseerd na 2 jaar)

### 9.5 Categorieën van ontvangers
- **Intern**: Marketing team
- **Extern**: E-mailprovider (bijv. Mailchimp/SendGrid - indien geïmplementeerd)

### 9.6 Doorgifte naar derde landen
- Afhankelijk van gekozen e-mailprovider (SCC's vereist)

### 9.7 Bewaartermijn
- **Marketing consent**: Automatisch vervallen na 2 jaar (moet herbevestigd worden)
- **E-mailadres**: Verwijderd uit marketinglijst bij opt-out
- **Interactiegegevens**: Geanonimiseerd na 2 jaar

### 9.8 Technische en organisatorische maatregelen
- Database encryptie at rest
- TLS/SSL encryptie
- Expliciete opt-in (geen pre-checked checkboxes)
- Makkelijke opt-out link in elke e-mail
- Automatische consent expiratie na 2 jaar
- Gescheiden opslag marketing consent van andere data
- Audit logging van consent wijzigingen

---

## Gedeelde Verwerkers (Subverwerkers)

### Render.com (Hosting Provider)
- **Dienst**: Cloud hosting infrastructure
- **Locatie**: Frankfurt, Duitsland (EU)
- **Verwerkersovereenkomst**: Ja (Render DPA)
- **Doorgifte**: Binnen EU
- **Beveiligingsmaatregelen**: ISO 27001, SOC 2 Type II

### AWS S3 (File Storage)
- **Dienst**: Object storage voor attachments, logo's, PDF's
- **Locatie**: eu-central-1 (Frankfurt) primair, mogelijk VS backup
- **Verwerkersovereenkomst**: Ja (AWS DPA)
- **Doorgifte**: Mogelijk naar VS (AWS SCC's)
- **Beveiligingsmaatregelen**: ISO 27001, SOC 2, encryption at rest

### Twilio (Telefoniediensten)
- **Dienst**: Voice AI, SMS notificaties
- **Locatie**: VS (met EU endpoints)
- **Verwerkersovereenkomst**: Ja (Twilio DPA)
- **Doorgifte**: VS (Twilio SCC's)
- **Beveiligingsmaatregelen**: ISO 27001, SOC 2 Type II

### OpenAI (AI Services)
- **Dienst**: E-mail analyse, transcriptie (Whisper)
- **Locatie**: VS
- **Verwerkersovereenkomst**: Ja (OpenAI DPA voor enterprise)
- **Doorgifte**: Alleen geanonimiseerde data (geen PII)
- **Beveiligingsmaatregelen**: SOC 2 Type II, data niet gebruikt voor model training (enterprise tier)

### Google OAuth / Microsoft OAuth (Authenticatie)
- **Dienst**: Single Sign-On authenticatie
- **Locatie**: Wereldwijd (VS primair)
- **Verwerkersovereenkomst**: Google/Microsoft DPA
- **Doorgifte**: VS (SCC's)
- **Beveiligingsmaatregelen**: ISO 27001, SOC 2

---

## Technische en Organisatorische Maatregelen (Algemeen)

### Technische maatregelen
1. **Encryptie**:
   - TLS 1.3 voor data in transit
   - AES-256 encryptie at rest (database)
   - Bcrypt password hashing (workfactor 12)
   - S3 server-side encryption (SSE-S3)

2. **Toegangscontrole**:
   - Role-based access control (RBAC)
   - Multi-factor authenticatie voor admins (verplicht)
   - OAuth 2.0 voor gebruikers (optioneel)
   - Sessie timeouts (30 minuten inactiviteit)

3. **Data minimalisatie**:
   - Automatische anonimisering via cron jobs
   - Geen opslag van credit card data (indien betaling geïmplementeerd)
   - PII-filtering voor AI services

4. **Monitoring & Logging**:
   - Audit trail voor alle gevoelige acties
   - Real-time security monitoring (Render.com)
   - Automatische alerts bij ongebruikelijke activiteit

5. **Backup & Recovery**:
   - Dagelijkse geautomatiseerde backups (Render.com)
   - 30-dagen backup retention
   - Disaster recovery plan (RTO: 4 uur, RPO: 24 uur)

### Organisatorische maatregelen
1. **Privacy by Design**:
   - Privacy impact assessments voor nieuwe features
   - Data protection in ontwikkelproces
   - Minimale data verzameling

2. **Beleid & Procedures**:
   - Privacy policy (gepubliceerd)
   - Datalek-procedure (intern document)
   - Privacy verzoek-procedure

3. **Training & Awareness**:
   - Privacy onboarding voor nieuwe medewerkers
   - Jaarlijkse privacy refresher training
   - Awareness campagnes

4. **Contractbeheer**:
   - Verwerkersovereenkomsten met alle subverwerkers
   - Jaarlijkse review van DPA's
   - Register van subverwerkers

5. **Incident Response**:
   - Datalek-procedure (72-uur meldplicht AP)
   - Security incident log
   - Contact met Autoriteit Persoonsgegevens

---

## Review en Updates

### Reviewfrequentie
- **Minimaal**: 1x per jaar (januari)
- **Bij wijzigingen**: Nieuwe verwerkingsactiviteiten, nieuwe subverwerkers, nieuwe rechtsgrondslagen

### Verantwoordelijke voor review
- CTO / Technical Lead
- In samenwerking met legal counsel (indien beschikbaar)

### Changelog
| Versie | Datum | Wijziging | Door |
|--------|-------|-----------|------|
| 1.0 | 20-12-2024 | Eerste versie, alle 9 verwerkingsactiviteiten gedocumenteerd | [NAAM] |
|  |  |  |  |

---

## Bijlagen

1. **Privacyverklaring** (extern gepubliceerd): `/docs/legal/privacy_policy.md`
2. **Algemene Voorwaarden Gebruiker**: `/docs/legal/t_c_new_user.md`
3. **Algemene Voorwaarden Boeking**: `/docs/legal/t_c_booking_customer.md`
4. **Data Inventory**: `/docs/privacy_compliance/DATA_INVENTORY.md`
5. **DPA's van subverwerkers**: (nog te downloaden en archiveren)

---

## Handtekening

**Naam**: [INVULLEN - CTO/Legal Counsel]  
**Functie**: [INVULLEN]  
**Datum**: ____________________  
**Handtekening**: ____________________

---

*Dit document is opgesteld conform artikel 30 AVG en dient als intern document voor de verwerkingsverantwoordelijke. Het kan worden opgevraagd door de Autoriteit Persoonsgegevens.*
