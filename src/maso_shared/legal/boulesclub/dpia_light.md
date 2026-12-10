# DPIA-light - Data Protection Impact Assessment

**MaSolution B.V.**  
**Platform**: MaSolution Platform  
**Versie**: 1.0  
**Datum**: 20 december 2024  
**Status**: Definitief  
**Volgende Review**: 20 december 2025

---

## 1. INLEIDING

### 1.1 Wat is een DPIA?

Een Data Protection Impact Assessment (DPIA), ook wel gegevensbeschermingseffectbeoordeling (GEB) genoemd, is een proces om **privacy-risico's** systematisch te identificeren en te minimaliseren.

### 1.2 Wettelijke Verplichting (GDPR Artikel 35)

Een DPIA is **verplicht** wanneer een verwerkingsactiviteit waarschijnlijk een **hoog risico** inhoudt voor de rechten en vrijheden van natuurlijke personen.

**Onze DPIA is verplicht omdat**:
- ✅ **Bijzondere categorieën persoonsgegevens** (GDPR Art. 9): Gezondheidsgegevens (allergieën, dieetwensen)
- ✅ **Grootschalige verwerking**: Multi-tenant SaaS platform met 50+ tabellen, 1000+ gebruikers verwacht
- ✅ **Geautomatiseerde besluitvorming**: AI-analyse van e-mails en gesprekken
- ✅ **Systematische monitoring**: Voice AI call recordings, e-mail sync

### 1.3 Scope van deze DPIA

Deze DPIA-light beoordeelt de volgende verwerkingsactiviteiten:
1. **Boekingssysteem met gezondheidsgegevens** (allergieën, dieetwensen)
2. **Voice AI en gesprekstranscripties** (opname, transcriptie, AI-analyse)
3. **E-mail intelligente inbox** (sync, classificatie, AI-analyse)
4. **Gastprofielbeheer** (terugkerende klanten, voorkeuren)

**Niet in scope**: 
- Basis accountbeheer (laag risico)
- Offertesysteem (reguliere persoonsgegevens)
- Audit logging (beveiligingsmaatregel)

---

## 2. BESCHRIJVING VAN VERWERKINGSACTIVITEITEN

### 2.1 Verwerkingsactiviteit 1: Boekingssysteem met Gezondheidsgegevens

**Doel**: Reserveringen beheren met accommodatie van speciale dieetwensen en allergieën

**Categorieën betrokkenen**:
- Gasten die een boeking maken
- Terugkerende gasten met profiel

**Categorieën persoonsgegevens**:
- **Regulier**: Naam, e-mail, telefoonnummer, boekingsdetails
- **Bijzondere categorie (Art. 9)**: Allergieën, dieetwensen, andere gezondheidsgerelateerde verzoeken

**Rechtsgrondslag**:
- Reguliere data: Uitvoering overeenkomst (Art. 6(1)(b))
- Gezondheidsgegevens: **Expliciete toestemming** (Art. 9(2)(a))

**Bewaartermijn**:
- Boekingsdata: 6 maanden → geanonimiseerd
- Gezondheidsgegevens: 6 maanden → volledig verwijderd (geen anonimisering)

**Gedeelde ontvangers**:
- Organisatie/venue (primaire data controller)
- Catering/keukenpersoneel (indien relevant)
- Render.com (hosting, EU Frankfurt)

**Gegevensoverdracht buiten EU**: Nee (Render.com hosting in Frankfurt)

---

### 2.2 Verwerkingsactiviteit 2: Voice AI en Gesprekstranscripties

**Doel**: Automatisch beantwoorden van telefoontjes, kwaliteitsbewaking, AI model training

**Categorieën betrokkenen**:
- Bellers (klanten, prospects)
- Gebruikers die gebeld worden

**Categorieën persoonsgegevens**:
- Telefoonnummer (caller ID)
- Naam (uit gesprek afgeleid)
- Gespreksinhoud (audio + transcript)
- Metadata (datum, tijd, duur)

**Rechtsgrondslag**:
- Primair: Uitvoering overeenkomst (Art. 6(1)(b))
- AI training: Gerechtvaardigd belang (Art. 6(1)(f)) - alleen geanonimiseerd

**Bewaartermijn**:
- PII (naam, nummer): 90 dagen → geanonimiseerd
- Audio-opname: 90 dagen → verwijderd
- Geanonimiseerde transcripts: Onbeperkt (AI training)

**Gedeelde ontvangers**:
- Organisatie (primaire data controller)
- Twilio (telefoniedienst, VS met SCC's)
- OpenAI (transcriptie Whisper API + data extractie, VS met SCC's)

**Gegevensoverdracht buiten EU**: 
- Ja (Twilio VS, OpenAI VS)
- Waarborg: Standard Contractual Clauses (SCC's)
- OpenAI: Persoonsgegevens nodig voor data extractie, maar GEEN gebruik voor model training

---

### 2.3 Verwerkingsactiviteit 3: E-mail Intelligente Inbox

**Doel**: E-mailbeheer, classificatie, auto-reply suggesties, sentiment analyse

**Categorieën betrokkenen**:
- Platformgebruikers
- E-mailafzenders (klanten, prospects, partners)

**Categorieën persoonsgegevens**:
- E-mailadressen, namen
- E-mail inhoud (body, bijlagen)
- Metadata (timestamps, message ID)

**Rechtsgrondslag**:
- Primair: Uitvoering overeenkomst (Art. 6(1)(b))
- AI-analyse: Gerechtvaardigd belang (Art. 6(1)(f))

**Bewaartermijn**:
- E-mails: Account lifetime (gebruiker kan verwijderen)
- Bijlagen: Gekoppeld aan e-mail
- Auto-reply logs: Account lifetime (voorkomen duplicates)

**Gedeelde ontvangers**:
- Render.com (hosting, EU)
- AWS S3 (bijlagen, EU/VS met SCC's)
- OpenAI (sentiment analyse + data extractie, VS met SCC's)
- Google/Microsoft (OAuth sync, VS met SCC's)

**Gegevensoverdracht buiten EU**: 
- Ja (AWS mogelijk VS, OpenAI VS, Google/Microsoft VS)
- Waarborg: Standard Contractual Clauses (SCC's)
- OpenAI: Persoonsgegevens nodig voor data extractie, maar GEEN gebruik voor model training

---

### 2.4 Verwerkingsactiviteit 4: Gastprofielbeheer

**Doel**: Terugkerende gasten herkennen, voorkeuren onthouden, snellere boekingen

**Categorieën betrokkenen**:
- Terugkerende gasten (opt-in)

**Categorieën persoonsgegevens**:
- Naam, e-mail, telefoonnummer
- Voorkeuren (taal, favoriete tafel)
- Boekingshistorie
- Marketing consent

**Rechtsgrondslag**:
- Profiel creatie: Toestemming (Art. 6(1)(a)) - opt-in checkbox
- Gebruik voor boekingen: Uitvoering overeenkomst (Art. 6(1)(b))

**Bewaartermijn**:
- Actieve profielen: 2 jaar na laatste boeking
- Inactieve profielen: Geanonimiseerd na 2 jaar

**Gedeelde ontvangers**:
- Organisatie/venue
- Render.com (hosting, EU)

**Gegevensoverdracht buiten EU**: Nee

---

## 3. NOODZAAK EN EVENREDIGHEID

### 3.1 Noodzakelijkheidstoets

| Verwerkingsactiviteit | Noodzakelijk? | Motivering |
|----------------------|---------------|------------|
| **Boekingen (regulier)** | ✅ Ja | Kan niet zonder naam/contact voor reservering |
| **Gezondheidsgegevens** | ⚠️ Beperkt noodzakelijk | Alleen voor voedselveiligheid, opt-in vereist |
| **Voice AI opnames** | ✅ Ja | Nodig voor kwaliteitsbewaking en service delivery |
| **Voice AI PII bewaren > 90 dagen** | ❌ Nee | Anonimisering na 90 dagen voldoende |
| **E-mail sync** | ✅ Ja | Kernfunctionaliteit van platform |
| **AI-analyse e-mails** | ⚠️ Beperkt noodzakelijk | Verbetert service, maar PII moet verwijderd worden |
| **Gastprofielen** | ⚠️ Optioneel | Gebruiker moet opt-in, niet verplicht |

### 3.2 Evenredigheidstoets

**Balancering van belangen**:

| Belang Organisatie | Belang Betrokkene | Balans |
|-------------------|-------------------|---------|
| Voedselveiligheid (allergieën) | Privacy gezondheidsdata | ⚖️ Evenwichtig - expliciete consent + 6 maanden limiet |
| Kwaliteitsbewaking calls | Privacy gesprekken | ⚖️ Evenwichtig - anonimisering na 90 dagen |
| AI model training | Privacy transcripts | ⚖️ Evenwichtig - alleen geanonimiseerde data |
| E-mail service verbetering | Privacy e-mail inhoud | ⚖️ Evenwichtig - PII verwijderd voor AI-analyse |
| Snellere boekingen (profielen) | Privacy voorkeuren | ✅ Geen probleem - opt-in vereist |

**Conclusie**: Verwerkingen zijn evenredig mits:
- ✅ Expliciete consent voor gezondheidsgegevens
- ✅ Anonimisering na bewaartermijnen
- ✅ PII-filtering voor AI services
- ✅ Opt-in voor gastprofielen

---

## 4. RISICO-IDENTIFICATIE

### 4.1 Risico 1: Ongeautoriseerde toegang tot gezondheidsgegevens

**Verwerkingsactiviteit**: Boekingssysteem (allergieën, dieetwensen)

**Risicobeschrijving**: 
- Medewerkers kunnen gezondheidsgegevens zien zonder geldige reden
- Database breach kan gezondheidsgegevens blootstellen
- Gezondheidsgegevens niet versleuteld

**Impact op betrokkenen**: 
- **HOOG**: Gezondheidsgegevens zijn extra gevoelig (GDPR Art. 9)
- Stigmatisering, discriminatie mogelijk
- Voedselveiligheidsrisico's bij verkeerde info

**Waarschijnlijkheid**: MIDDEL (zonder maatregelen)

**Risiconiveau**: 🔴 **HOOG** (Impact: Hoog × Waarschijnlijkheid: Middel)

---

### 4.2 Risico 2: Opslag gezondheidsgegevens zonder consent

**Verwerkingsactiviteit**: Boekingssysteem

**Risicobeschrijving**: 
- Gebruiker voert allergieën in zonder expliciete toestemming te geven
- Database accepteert gezondheidsgegevens zonder consent flag
- AVG overtreding (Art. 9 vereist expliciete consent)

**Impact op betrokkenen**: 
- **HOOG**: Onrechtmatige verwerking bijzondere gegevens
- Recht op schadevergoeding (Art. 82 GDPR)

**Waarschijnlijkheid**: HOOG (zonder technische preventie)

**Risiconiveau**: 🔴 **ZEER HOOG** (Impact: Hoog × Waarschijnlijkheid: Hoog)

---

### 4.3 Risico 3: PII gebruikt voor AI model training bij OpenAI

**Verwerkingsactiviteit**: Voice AI, E-mail analyse

**Risicobeschrijving**: 
- Persoonsgegevens (namen, e-mails, telefoonnummers) worden naar OpenAI API gestuurd voor data extractie
- Risico dat data wordt gebruikt voor model training (indien opt-in per ongeluk actief)
- Data exposure buiten EU

**Impact op betrokkenen**: 
- **HOOG**: PII gebruikt om AI modellen te verbeteren zonder expliciete toestemming
- Privacy schending, verlies van controle

**Waarschijnlijkheid**: LAAG (OpenAI API default: geen training op customer data)

**Risiconiveau**: � **MIDDEL** (Impact: Hoog × Waarschijnlijkheid: Laag)

---

### 4.4 Risico 4: Onbeperkte bewaring van voice recordings

**Verwerkingsactiviteit**: Voice AI

**Risicobeschrijving**: 
- Audio-opnames blijven onbeperkt bewaard
- Geen duidelijke bewaartermijn
- Onnodige privacy inbreuk

**Impact op betrokkenen**: 
- **MIDDEL**: Privacy schending, geen direct schaderisico
- AVG overtreding (data minimalisatie principe)

**Waarschijnlijkheid**: HOOG (zonder automatische cleanup)

**Risiconiveau**: 🟠 **MIDDEL-HOOG** (Impact: Middel × Waarschijnlijkheid: Hoog)

---

### 4.5 Risico 5: Gastprofielen blijven onbeperkt actief

**Verwerkingsactiviteit**: Gastprofielbeheer

**Risicobeschrijving**: 
- Profielen van inactieve gasten blijven jaren bewaard
- Geen automatische cleanup
- Onnodige dataverzameling

**Impact op betrokkenen**: 
- **LAAG**: Beperkte privacy impact bij basis contactgegevens
- AVG overtreding (storage limitation principe)

**Waarschijnlijkheid**: HOOG (zonder cleanup)

**Risiconiveau**: 🟡 **MIDDEL** (Impact: Laag × Waarschijnlijkheid: Hoog)

---

### 4.6 Risico 6: Database breach met PII

**Verwerkingsactiviteit**: Alle verwerkingen

**Risicobeschrijving**: 
- Ongeautoriseerde toegang tot PostgreSQL database
- SQL injection aanval
- Gestolen backup zonder encryptie

**Impact op betrokkenen**: 
- **ZEER HOOG**: Grootschalige data breach
- Identiteitsfraude, phishing, reputatieschade
- Gezondheidsgegevens gelekt

**Waarschijnlijkheid**: LAAG (met goede beveiliging)

**Risiconiveau**: 🟠 **MIDDEL-HOOG** (Impact: Zeer Hoog × Waarschijnlijkheid: Laag)

---

### 4.7 Risico 7: Onvoldoende toegangscontrole

**Verwerkingsactiviteit**: Alle verwerkingen

**Risicobeschrijving**: 
- Te veel medewerkers hebben admin toegang
- Geen logging van toegang tot gevoelige data
- Geen MFA voor admin accounts

**Impact op betrokkenen**: 
- **HOOG**: Insider threat, ongeautoriseerde toegang
- Potentieel misbruik van data

**Waarschijnlijkheid**: MIDDEL (zonder strikte RBAC)

**Risiconiveau**: 🟠 **MIDDEL-HOOG** (Impact: Hoog × Waarschijnlijkheid: Middel)

---

### 4.8 Risico 8: Third-party data breach (subverwerkers)

**Verwerkingsactiviteit**: Alle verwerkingen via Render, AWS, Twilio

**Risicobeschrijving**: 
- Data breach bij Render, AWS, of Twilio
- SLA's niet nageleefd
- Geen DPA's op orde

**Impact op betrokkenen**: 
- **HOOG**: Grootschalige exposure via supply chain
- Wij blijven verantwoordelijk (Art. 28 GDPR)

**Waarschijnlijkheid**: LAAG (gerenommeerde providers, ISO/SOC certificeringen)

**Risiconiveau**: 🟡 **MIDDEL** (Impact: Hoog × Waarschijnlijkheid: Laag)

---

## 5. MAATREGELEN TER BEPERKING VAN RISICO'S

### 5.1 Maatregel voor Risico 1: Gezondheidsgegevens beveiliging

**Technische maatregelen**:
1. ✅ **Database encryptie at rest** (AES-256 via Render)
2. ✅ **TLS 1.3 encryptie in transit**
3. ✅ **Role-based access control (RBAC)**:
   - Alleen organisatie-eigenaar ziet gezondheidsgegevens
   - Geen platform admins (tenzij support verzoek)
4. ✅ **Audit logging** van alle toegang tot booking records met health data
5. ✅ **Automatische verwijdering** na 6 maanden (geen anonimisering)

**Organisatorische maatregelen**:
1. ✅ **Need-to-know principe**: Alleen keukenpersoneel ziet allergieën
2. ✅ **Confidentiality agreements** voor alle medewerkers

**Restrisico na maatregelen**: 🟢 **LAAG**

---

### 5.2 Maatregel voor Risico 2: Database trigger voor consent enforcement

**Technische maatregelen**:
1. ✅ **PostgreSQL trigger** (US-003):
   ```sql
   CREATE TRIGGER enforce_health_data_consent
   BEFORE INSERT OR UPDATE ON bookings
   FOR EACH ROW
   EXECUTE FUNCTION check_health_data_consent();
   ```
   - Verhindert opslag van health data zonder `health_data_consent = TRUE`
   - Gooit error als consent ontbreekt
   
2. ✅ **Frontend validation** (US-009):
   - Disabled allergieën/dieetwensen velden totdat consent checkbox gecheckt
   - Expliciete waarschuwing: "Dit is gevoelige gezondheidsdata"
   
3. ✅ **Separate consent checkbox** (niet onderdeel van algemene T&C)

**Organisatorische maatregelen**:
1. ✅ **Informatieplicht**: Duidelijke uitleg waarom consent nodig is
2. ✅ **Withdrawal procedure**: E-mail naar venue of privacy@masolution.nl

**Restrisico na maatregelen**: 🟢 **ZEER LAAG** (technisch afgedwongen)

---

### 5.3 Maatregel voor Risico 3: Geen model training bij OpenAI

**Belangrijke verduidelijking**:
- ❌ **GEEN PII-filtering**: We hebben persoonsgegevens nodig voor data extractie (LLM moet namen, emails, telefoonnummers kunnen herkennen uit tekst)
- ✅ **WEL bescherming tegen model training**: OpenAI API gebruikt data NIET voor training (default policy)

**Technische maatregelen**:
1. ✅ **OpenAI API gebruik** (GEEN model training):
   - **Wij gebruiken OpenAI API**, NIET custom model training
   - Data wordt **NIET gebruikt om OpenAI's modellen te trainen**
   - Per OpenAI Terms of Service (API usage): "OpenAI will not use data submitted by customers via our API to train or improve our models, unless you explicitly opt-in"
   - Wij hebben **NIET** geopt-in voor model training
   - Data blijft maximaal 30 dagen bij OpenAI voor misbruik-detectie, daarna permanent verwijderd
   - DPA met OpenAI bevat explicit clause: "No training on customer data"
   - **Zero Data Retention (ZDR)** mogelijk voor eligible endpoints (data direct verwijderd na response)
   
2. ✅ **API configuratie monitoring**: 
   - Quarterly check: Geen opt-in voor model training actief
   - Alert indien API settings wijzigen
   
3. ✅ **API call logging**: Audit trail voor compliance verificatie

**Organisatorische maatregelen**:
1. ✅ **DPA met OpenAI** getekend (Art. 28 GDPR)
2. ✅ **Standard Contractual Clauses** voor EU-US data transfer
3. ✅ **Privacy Policy vermelding**: "We gebruiken OpenAI voor data extractie, niet voor model training"
4. ✅ **Jaarlijkse review**: Verifieer OpenAI API settings + DPA compliance

**Restrisico na maatregelen**: 🟢 **ZEER LAAG**

---

### 5.4 Maatregel voor Risico 4: Automatische cleanup call recordings

**Technische maatregelen**:
1. ✅ **Cron job** (US-012): Wekelijks Sunday 3 AM UTC
   ```python
   # Anonimiseer calls ouder dan 90 dagen
   UPDATE call_logs
   SET 
     caller_phone = '[PHONE]',
     caller_name = '[NAME]',
     transcript = anonymize_transcript(transcript)
   WHERE created_at < NOW() - INTERVAL '90 days'
     AND caller_phone IS NOT NULL;
   
   # Verwijder audio recordings
   DELETE FROM call_audio_files
   WHERE created_at < NOW() - INTERVAL '90 days';
   ```

2. ✅ **Monitoring**: Alert als script faalt

**Organisatorische maatregelen**:
1. ✅ **Informatieplicht**: Vermelding in Privacy Policy
2. ✅ **Call recording notice**: Melding aan begin van gesprek

**Restrisico na maatregelen**: 🟢 **ZEER LAAG**

---

### 5.5 Maatregel voor Risico 5: Automatische cleanup gastprofielen

**Technische maatregelen**:
1. ✅ **Cron job** (US-011): Wekelijks Sunday 4 AM UTC
   ```python
   # Anonimiseer profielen zonder activiteit > 2 jaar
   UPDATE guest_profiles
   SET 
     name = 'ANONYMIZED',
     email = NULL,
     phone = NULL,
     notes = NULL,
     anonymized_at = NOW()
   WHERE last_visit_date < NOW() - INTERVAL '2 years'
     AND anonymized_at IS NULL;
   ```

2. ✅ **Soft delete**: Statistieken blijven (aantal bezoeken), PII weg

**Organisatorische maatregelen**:
1. ✅ **Informatieplicht**: Vermelding in Privacy Policy + T&C Booking
2. ✅ **Opt-in consent**: Checkbox "Remember my details" in booking form

**Restrisico na maatregelen**: 🟢 **ZEER LAAG**

---

### 5.6 Maatregel voor Risico 6: Database breach preventie

**Technische maatregelen**:
1. ✅ **Prepared statements** (SQL injection preventie)
2. ✅ **Database firewall**: Alleen Render app servers toegang
3. ✅ **Encrypted backups**: Render automated backups encrypted
4. ✅ **Least privilege**: App database user heeft geen DROP/TRUNCATE rechten
5. ✅ **Real-time monitoring**: Render security alerts
6. ✅ **Dependency scanning**: Automated security updates

**Organisatorische maatregelen**:
1. ✅ **Incident response plan**: Datalek-procedure (zie apart document)
2. ✅ **72-hour breach notification** aan AP en betrokkenen
3. ✅ **Regular security audits**

**Restrisico na maatregelen**: 🟢 **LAAG**

---

### 5.7 Maatregel voor Risico 7: Strikte toegangscontrole

**Technische maatregelen**:
1. ✅ **RBAC** (4 niveaus):
   - Superadmin (platform operators - MFA verplicht)
   - Admin (organisation owners)
   - Member (organisation employees - beperkt)
   - User (basic access)
   
2. ✅ **MFA verplicht** voor Superadmin en Admin rollen
3. ✅ **Audit logging** (US-015 t/m US-018):
   - Alle toegang tot bookings, emails, guest profiles
   - IP address, timestamp, user, action
   - 1 jaar bewaren
   
4. ✅ **Session timeouts**: 30 minuten inactiviteit

**Organisatorische maatregelen**:
1. ✅ **Least privilege principe**: Alleen toegang wat nodig is
2. ✅ **Quarterly access review**: Wie heeft toegang tot wat?
3. ✅ **Offboarding procedure**: Direct toegang intrekken bij vertrek

**Restrisico na maatregelen**: 🟢 **LAAG**

---

### 5.8 Maatregel voor Risico 8: Subverwerker due diligence

**Contractuele maatregelen**:
1. ✅ **DPA's** met alle subverwerkers (Art. 28 GDPR):
   - Render DPA (signed)
   - AWS DPA (signed)
   - Twilio DPA (signed)
   - OpenAI DPA (enterprise tier)
   - Google/Microsoft DPA (workspace agreements)
   
2. ✅ **Standard Contractual Clauses** voor VS transfers
3. ✅ **SLA's** met uptime guarantees

**Organisatorische maatregelen**:
1. ✅ **Jaarlijkse review** van subverwerkers:
   - Certificeringen (ISO 27001, SOC 2)
   - Incident history
   - Compliance updates
   - **OpenAI API**: Verifieer geen opt-in voor model training
   
2. ✅ **Subverwerker register** (in Verwerkingsregister)
3. ✅ **Change policy**: Klanten 30 dagen vooraf informeren

**Restrisico na maatregelen**: 🟢 **LAAG**

---

## 6. RISICOANALYSE SAMENVATTING

### 6.1 Risico's voor en na maatregelen

| # | Risico | Voor | Na | Status |
|---|--------|------|-----|--------|
| 1 | Ongeautoriseerde toegang gezondheidsgegevens | 🔴 Hoog | 🟢 Laag | ✅ Mitigatie compleet |
| 2 | Opslag health data zonder consent | 🔴 Zeer Hoog | 🟢 Zeer Laag | ✅ Technisch afgedwongen |
| 3 | PII gebruikt voor AI model training | 🟡 Middel | � Zeer Laag | ✅ Geen opt-in training |
| 4 | Onbeperkte call recordings | 🟠 Middel-Hoog | 🟢 Zeer Laag | ✅ Auto-cleanup script |
| 5 | Onbeperkte gastprofielen | 🟡 Middel | 🟢 Zeer Laag | ✅ Auto-cleanup script |
| 6 | Database breach | 🟠 Middel-Hoog | 🟢 Laag | ✅ Multi-layer security |
| 7 | Onvoldoende toegangscontrole | 🟠 Middel-Hoog | 🟢 Laag | ✅ RBAC + MFA + audit |
| 8 | Third-party data breach | 🟡 Middel | 🟢 Laag | ✅ DPA's + due diligence |

### 6.2 Restrisico Acceptatie

**Alle restrisico's na maatregelen: 🟢 LAAG of 🟢 ZEER LAAG**

**Conclusie**: De verwerkingsactiviteiten kunnen doorgaan onder de volgende voorwaarden:
- ✅ Alle 22 user stories worden geïmplementeerd (zie `/docs/work/README.md`)
- ✅ Database triggers worden deployed (US-003) samen met frontend consent (US-009)
- ✅ Anonimisering scripts draaien wekelijks
- ✅ DPA's zijn getekend met alle subverwerkers
- ✅ MFA is verplicht voor admin accounts

**De restrisico's zijn acceptabel** omdat:
1. Impact op betrokkenen is geminimaliseerd (data minimalisatie, anonimisering)
2. Technische maatregelen zijn robuust (encryptie, RBAC, triggers)
3. Organisatorische maatregelen zijn op orde (training, DPA's, procedures)
4. Privacy by Design is toegepast (consent, cleanup, audit logging)

---

## 7. CONSULTATIE VAN BETROKKENEN

### 7.1 Hoe betrokkenen zijn geraadpleegd

**Gezondheidsgegevens (allergieën)**:
- ✅ Expliciete consent checkbox in booking form
- ✅ Duidelijke uitleg waarom data nodig is (voedselveiligheid)
- ✅ Informatie over bewaartermijn (6 maanden)
- ✅ Mogelijkheid om consent te weigeren (boeking gaat door, maar geen accommodatie dieetwensen)

**Voice AI call recordings**:
- ✅ Melding aan begin van gesprek: "Dit gesprek wordt opgenomen voor kwaliteitsdoeleinden"
- ✅ Privacy Policy vermeldt: 90 dagen bewaren, dan anonimiseren
- ✅ Mogelijkheid om opname te weigeren (alternatieve contactmethode: e-mail)

**E-mail sync en analyse**:
- ✅ Duidelijke uitleg in onboarding: "We analyseren je e-mails om te classificeren"
- ✅ Privacy Policy vermeldt: Anonimisering voor AI-analyse
- ✅ Gebruiker kan e-mail sync uitschakelen (maar verliest kernfunctionaliteit)

**Gastprofielen**:
- ✅ Opt-in checkbox: "Remember my details for future bookings"
- ✅ Duidelijke uitleg: "We bewaren je gegevens 2 jaar"
- ✅ Mogelijkheid om profiel te verwijderen (via privacy@masolution.nl)

### 7.2 Feedback betrokkenen

**Nog te implementeren** (na go-live):
- User testing van consent flows
- Feedback formulier in Privacy Policy
- Jaarlijkse survey over privacy ervaring

---

## 8. BETROKKENHEID FUNCTIONARIS GEGEVENSBESCHERMING

### 8.1 FG Status

MaSolution B.V. heeft **geen verplichte Functionaris Gegevensbescherming (FG)** omdat:
- ❌ Minder dan 250 medewerkers
- ❌ Geen grootschalige verwerking van bijzondere persoonsgegevens als **kernactiviteit**
  - Gezondheidsgegevens zijn **niet** de kernactiviteit (booking platform is de kernactiviteit)
  - Gezondheidsgegevens zijn beperkt tot allergieën voor voedselveiligheid

**Echter**: We hebben wel dpo@masolution.nl e-mailadres aangemaakt voor:
- Contact voor betrokkenen die privacy vragen hebben
- Mogelijk toekomstige FG (indien schaalgroei > 250 medewerkers)

### 8.2 FG Advies (indien van toepassing in toekomst)

**Indien FG wordt aangesteld, zal deze**:
- Review van deze DPIA jaarlijks
- Advisering bij nieuwe features met privacy impact
- Contact met Autoriteit Persoonsgegevens bij onduidelijkheden
- Privacy training voor medewerkers

---

## 9. CONCLUSIE EN GOEDKEURING

### 9.1 Conclusie

Deze DPIA-light heeft **8 privacy-risico's** geïdentificeerd in de verwerkingsactiviteiten van het MaSolution Platform:

**Kritieke risico's (voor maatregelen)**:
- 🔴 Ongeautoriseerde toegang tot gezondheidsgegevens
- 🔴 Opslag gezondheidsgegevens zonder consent
- 🔴 PII in AI training data (OpenAI)

**Alle risico's zijn gemitigeerd tot 🟢 LAAG of 🟢 ZEER LAAG** door:
1. **Technische maatregelen**: Database triggers, encryptie, RBAC, MFA, anonimisering scripts, PII-filtering
2. **Organisatorische maatregelen**: DPA's, privacy training, incident response plan, consent procedures
3. **Privacy by Design**: Expliciete consent, data minimalisatie, automatische cleanup, audit logging

### 9.2 Aanbevelingen

**Voor go-live**:
- ✅ Implementeer alle 22 user stories (zie `/docs/work/README.md`)
- ✅ Test database trigger voor health data consent (US-003)
- ✅ Test anonimisering scripts met production-like data
- ✅ Verifieer DPA's met alle subverwerkers
- ✅ Enable MFA voor alle admin accounts

**Na go-live (binnen 3 maanden)**:
- Voer penetration test uit
- User testing van consent flows
- Review van audit logs (zijn ze compleet?)
- Incident response drill (test datalek-procedure)
- **Verifieer OpenAI API**: Geen opt-in voor model training, check DPA

**Jaarlijkse review**:
- Update DPIA bij nieuwe features
- Review van subverwerkers (certificeringen, incidents, OpenAI API settings)
- Betrokken feedback survey

### 9.3 Goedkeuring

**Deze DPIA is goedgekeurd door**:

| Rol | Naam | Handtekening | Datum |
|-----|------|--------------|-------|
| **CTO / Technical Lead** | [NAAM INVULLEN] | _________________ | ____/____/2024 |
| **Legal Counsel** (indien aanwezig) | [NAAM INVULLEN] | _________________ | ____/____/2024 |
| **Privacy Contact** | [NAAM INVULLEN] | _________________ | ____/____/2024 |

**Volgende review**: 20 december 2025 (of eerder bij material changes)

---

## 10. BIJLAGEN

### 10.1 Referenties

1. **Verwerkingsregister**: `/docs/legal/verwerkingsregister.md`
2. **Privacy Policy**: `/docs/legal/privacy_policy.md`
3. **Data Inventory**: `/docs/privacy_compliance/DATA_INVENTORY.md`
4. **User Stories**: `/docs/work/README.md` (22 stories, 95 uur implementatie)
5. **Datalek-procedure**: `/docs/legal/datalek_procedure.md` (nog aan te maken)

### 10.2 Autoriteit Persoonsgegevens Resources

- **DPIA Templates**: https://autoriteitpersoonsgegevens.nl/nl/onderwerpen/avg-europese-privacywetgeving/data-protection-impact-assessment-dpia
- **DPIA Verplicht?**: https://autoriteitpersoonsgegevens.nl/nl/zelf-doen/data-protection-impact-assessment-dpia/wanneer-dpia-verplicht
- **Meldplicht datalekken**: https://autoriteitpersoonsgegevens.nl/nl/onderwerpen/beveiliging/meldplicht-datalekken

### 10.3 GDPR Artikelen

- **Art. 9**: Verwerking bijzondere categorieën persoonsgegevens (gezondheidsgegevens)
- **Art. 28**: Verwerker (DPA's met subverwerkers)
- **Art. 32**: Beveiliging van de verwerking (TOM)
- **Art. 35**: Gegevensbeschermingseffectbeoordeling (DPIA)
- **Art. 82**: Recht op schadevergoeding

---

**Einde DPIA-light**

**Versie**: 1.0  
**Datum**: 20 december 2024  
**Status**: ✅ Definitief  
**Volgende Review**: 20 december 2025
