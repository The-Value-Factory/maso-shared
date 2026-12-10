# Processing Register (Record of Processing Activities)

**MaSolution B.V.**  
**Version**: 1.0  
**Date**: December 20, 2024  
**Status**: Draft  
**Last Updated**: December 20, 2024

---

## Introduction

This processing register has been prepared in accordance with Article 30 of the General Data Protection Regulation (GDPR). It contains an overview of all processing activities in which MaSolution B.V. processes personal data.

**Data Controller**:  
MaSolution B.V.  
Chamber of Commerce (KVK): [TO BE FILLED]  
VAT: [TO BE FILLED]  
Address: [TO BE FILLED]  
Email: privacy@masolution.nl  
Phone: [TO BE FILLED]

**Data Protection Officer (DPO)**: Not required (< 250 employees and no large-scale processing of special categories of personal data as core activity).

---

## Processing Activity 1: Platform User Management

### 1.1 Purpose of Processing
- Creating and managing user accounts for the MaSolution Platform
- Authentication and authorization of users
- Communication with users about their account
- Security and fraud prevention

### 1.2 Legal Basis
- **Primary**: Performance of contract (Article 6(1)(b) GDPR) - service agreement with user
- **Secondary**: Legitimate interest (Article 6(1)(f) GDPR) - security and fraud prevention

### 1.3 Categories of Data Subjects
- Registered users of the MaSolution Platform (business users)
- Organization administrators
- Employees of customer organizations

### 1.4 Categories of Personal Data
- **Identification data**: name, email address
- **Account data**: username, password (hashed), phone number, profile photo
- **Authentication data**: OAuth tokens (Google/Microsoft), session information
- **Technical data**: IP address, browser, device type, last login timestamp
- **Organization data**: organization name, role within organization

### 1.5 Categories of Recipients
- **Internal**: Platform administrators (only for support requests)
- **External**:
  - Render.com (hosting)
  - AWS S3 (storage of profile photos)
  - Google OAuth (authentication)
  - Microsoft OAuth (authentication)

### 1.6 Transfers to Third Countries
- AWS S3: Possible transfer to US (AWS Standard Contractual Clauses)
- Google OAuth: Possible transfer to US (Google Standard Contractual Clauses)
- Microsoft OAuth: Possible transfer to US (Microsoft Standard Contractual Clauses)
- Safeguards: Standard Contractual Clauses (SCCs) approved by EU Commission

### 1.7 Retention Period
- **Active accounts**: As long as account is active
- **Deleted accounts**: Complete deletion within 30 days of deletion request
- **Audit logs**: 1 year

### 1.8 Technical and Organizational Measures
- Passwords hashed with bcrypt (workfactor 12)
- OAuth 2.0 tokens encrypted in database
- TLS/SSL encryption for data in transit
- Database encryption at rest (Render.com)
- Role-based access control (RBAC)
- Two-factor authentication (optional/required for admins)
- Audit logging of access and changes
- Automatic session expiration after inactivity

---

## Processing Activity 2: Booking and Reservation Management

### 2.1 Purpose of Processing
- Managing bookings and reservations for customers of our users
- Communication about reservations
- Analysis of booking patterns (anonymized)
- Administrative purposes

### 2.2 Legal Basis
- **Primary**: Performance of contract (Article 6(1)(b) GDPR) - reservation agreement between user and guest
- **Secondary**: Legitimate interest (Article 6(1)(f) GDPR) - business intelligence (anonymized after 6 months)
- **Health data**: Explicit consent (Article 9(2)(a) GDPR) - for allergies and dietary requirements

### 2.3 Categories of Data Subjects
- Guests/customers making a reservation via the platform
- Walk-in guests (physically present without prior reservation)

### 2.4 Categories of Personal Data
- **Identification data**: name, email address, phone number
- **Booking data**: date, time, number of people, table/resource number, status
- **Health data** (SPECIAL CATEGORY - Art. 9 GDPR): allergies, dietary requirements (only with explicit consent)
- **Comments**: free text field for special requests
- **Technical data**: IP address, source (website/phone/walk-in)

### 2.5 Categories of Recipients
- **Internal**: Organization owner of the booking, assigned employees
- **External**:
  - Render.com (hosting)
  - Email providers (confirmation emails via SMTP)
  - Twilio (SMS notifications - if activated)

### 2.6 Transfers to Third Countries
- Render.com: Hosting in Frankfurt, Germany (EU)
- Twilio: Possible transfer to US (Twilio Standard Contractual Clauses)

### 2.7 Retention Period
- **PII data**: 6 months after booking date, then anonymized
- **Anonymized booking data**: Unlimited (for business intelligence)
- **Health data**: Deleted after 6 months (no anonymization)
- **Audit logs**: 1 year

### 2.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption for data in transit
- Automatic anonymization after 6 months (weekly cron job)
- Database trigger: prevents storage of health data without explicit consent
- Role-based access control
- Audit logging of access and changes
- Explicit consent checkbox in booking form for health data

---

## Processing Activity 3: Guest Profile Management

### 3.1 Purpose of Processing
- Building guest profiles for returning customers
- Personalization of experience
- Preference and history tracking
- Marketing communication (with consent)

### 3.2 Legal Basis
- **Primary**: Performance of contract (Article 6(1)(b) GDPR)
- **Marketing**: Consent (Article 6(1)(a) GDPR) - opt-in via consent toggle

### 3.3 Categories of Data Subjects
- Returning guests who have a profile

### 3.4 Categories of Personal Data
- **Identification data**: name, email address, phone number
- **Preferences**: language preference, favorite table/location, communication preference
- **Historical data**: number of previous visits, average spending (anonymized after 2 years)
- **Marketing consent**: yes/no, date of consent
- **Technical data**: creation date, last modification

### 3.5 Categories of Recipients
- **Internal**: Organization owner, assigned employees
- **External**: Render.com (hosting)

### 3.6 Transfers to Third Countries
- None (Render.com hosting in Frankfurt, EU)

### 3.7 Retention Period
- **Active profiles with recent activity**: 2 years after last booking
- **Inactive profiles**: Anonymized after 2 years without activity
- **Marketing consent**: Automatically expires after 2 years (must be reconfirmed)

### 3.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Automatic anonymization after 2 years of inactivity (weekly cron job)
- Role-based access control
- Audit logging
- Opt-in consent toggle for marketing in UI

---

## Processing Activity 4: Email Communication and Intelligent Inbox

### 4.1 Purpose of Processing
- Managing email communication between users and their customers
- Automatic classification and prioritization of emails
- AI-driven suggestions for responses
- Storage of email conversations

### 4.2 Legal Basis
- **Primary**: Performance of contract (Article 6(1)(b) GDPR) - email management as part of service
- **Secondary**: Legitimate interest (Article 6(1)(f) GDPR) - service improvement via AI

### 4.3 Categories of Data Subjects
- Platform users
- Email senders (customers, prospects, partners)

### 4.4 Categories of Personal Data
- **Identification data**: name, email address
- **Communication content**: email body, subject, attachments
- **Metadata**: sent/received timestamps, message ID, thread ID
- **AI classification**: sentiment, priority, category (computed, not stored as PII)
- **Technical data**: IP address in email headers

### 4.5 Categories of Recipients
- **Internal**: Organization owner, assigned employees
- **External**:
  - Render.com (hosting)
  - AWS S3 (attachment storage)
  - OpenAI API (AI analysis - ANONYMIZED)
  - Email providers (SMTP for sending)

### 4.6 Transfers to Third Countries
- AWS S3: Possible US (AWS SCCs)
- OpenAI: US - only anonymized data (names/addresses replaced by placeholders)

### 4.7 Retention Period
- **Emails**: As long as account is active (user can delete)
- **Attachments**: As long as email exists
- **Auto-reply templates**: Account lifetime (prevent duplicate sends)
- **AI training data**: Anonymized, unlimited

### 4.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Attachments encrypted in S3 (SSE-S3)
- PII removal for AI analysis (regex-based anonymization)
- Role-based access control
- Audit logging
- No training of custom models on PII

---

## Processing Activity 5: Voice AI and Call Transcriptions

### 5.1 Purpose of Processing
- Automatic answering of phone calls
- Transcription of conversations
- AI training for speech recognition improvement
- Analysis of customer interactions

### 5.2 Legal Basis
- **Primary**: Performance of contract (Article 6(1)(b) GDPR) - Voice AI as part of service
- **AI Training**: Legitimate interest (Article 6(1)(f) GDPR) - service improvement via anonymized data

### 5.3 Categories of Data Subjects
- Callers (customers, prospects calling users)
- Users being called

### 5.4 Categories of Personal Data
- **Identification data**: name (from conversation), phone number (caller ID)
- **Call content**: audio recording, transcription text
- **Metadata**: date/time, duration, organization ID
- **Derived data**: sentiment, intent (computed)

### 5.5 Categories of Recipients
- **Internal**: Organization owner, assigned employees
- **External**:
  - Render.com (hosting)
  - Twilio (telephony services)
  - OpenAI Whisper API (transcription - ANONYMIZED)

### 5.6 Transfers to Third Countries
- Twilio: US (Twilio SCCs)
- OpenAI: US - only anonymized transcripts for AI training

### 5.7 Retention Period
- **PII data** (name, phone number): 90 days, then anonymized
- **Anonymized transcripts**: Unlimited (for AI training)
- **Audio recordings**: 90 days, then deleted

### 5.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Automatic anonymization after 90 days (weekly cron job)
  - Phone number → `[PHONE]`
  - Names → `[NAME]`
  - Email addresses → `[EMAIL]`
- Anonymized data used for AI training (no PII)
- Role-based access control
- Audit logging
- Information duty: notice at start of call

---

## Processing Activity 6: Quote Management

### 6.1 Purpose of Processing
- Creating and sending quotes to customers
- Following up on quotes
- Analysis of conversion ratios

### 6.2 Legal Basis
- **Primary**: Performance of contract / pre-contractual measures (Article 6(1)(b) GDPR)
- **Analysis**: Legitimate interest (Article 6(1)(f) GDPR) - anonymized after 6 months

### 6.3 Categories of Data Subjects
- Prospects and customers receiving a quote

### 6.4 Categories of Personal Data
- **Identification data**: name, email address, phone number, company name
- **Quote content**: products/services, prices, terms
- **Status**: sent, opened, accepted, rejected
- **Metadata**: creation date, expiration date, version number

### 6.5 Categories of Recipients
- **Internal**: Organization owner, sales employees
- **External**:
  - Render.com (hosting)
  - Email providers (sending via SMTP)
  - AWS S3 (PDF storage)

### 6.6 Transfers to Third Countries
- AWS S3: Possible US (AWS SCCs)

### 6.7 Retention Period
- **PII data**: 6 months after quote expiration date, then anonymized
- **Anonymized quote data**: Unlimited (conversion analysis)

### 6.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- PDFs encrypted in S3
- Automatic anonymization after 6 months (weekly cron job)
- Role-based access control
- Audit logging

---

## Processing Activity 7: Audit Logging

### 7.1 Purpose of Processing
- Security and fraud prevention
- GDPR compliance (demonstrating compliance)
- Investigation of security incidents
- Accountability

### 7.2 Legal Basis
- **Primary**: Legitimate interest (Article 6(1)(f) GDPR) - security and compliance
- **Secondary**: Legal obligation (Article 6(1)(c) GDPR) - accountability under GDPR

### 7.3 Categories of Data Subjects
- Platform users
- Administrators

### 7.4 Categories of Personal Data
- **Identification data**: user ID, email address, name
- **Action information**: action type, entity type, entity ID, old value, new value
- **Technical data**: IP address, timestamp, user agent

### 7.5 Categories of Recipients
- **Internal**: Platform administrators (only for security investigations)
- **External**: Render.com (hosting)

### 7.6 Transfers to Third Countries
- None (Render.com hosting in Frankfurt, EU)

### 7.7 Retention Period
- **Audit logs**: 1 year, then deleted

### 7.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Strict access control (admins only)
- Immutable logs (write-only)
- Automatic cleanup after 1 year (monthly cron job)

---

## Processing Activity 8: Privacy Requests (GDPR Rights)

### 8.1 Purpose of Processing
- Handling data subject rights under GDPR:
  - Right of access (Art. 15)
  - Right to rectification (Art. 16)
  - Right to erasure (Art. 17)
  - Right to data portability (Art. 20)

### 8.2 Legal Basis
- **Legal obligation** (Article 6(1)(c) GDPR) - compliance with GDPR obligations

### 8.3 Categories of Data Subjects
- Platform users
- Guests submitting privacy requests

### 8.4 Categories of Personal Data
- **Identification data**: name, email address (for verification)
- **Request information**: request type, date, status, explanation
- **Processor information**: assigned admin, processing time

### 8.5 Categories of Recipients
- **Internal**: Privacy administrators, platform administrators
- **External**: Render.com (hosting), email provider (communication)

### 8.6 Transfers to Third Countries
- None (unless data export to data subject in third country)

### 8.7 Retention Period
- **Privacy request record**: 3 years (proof of compliance)
- **Exported data**: Deleted after 30 days (if not downloaded)

### 8.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Multi-factor verification for privacy requests
- Automated data export (ZIP with all personal data)
- 30-day grace period for account deletion
- Audit logging of all requests
- Template emails for communication

---

## Processing Activity 9: Marketing and Newsletters

### 9.1 Purpose of Processing
- Sending newsletters (if opt-in)
- Product announcements
- Promotions and offers

### 9.2 Legal Basis
- **Consent** (Article 6(1)(a) GDPR) - opt-in via consent toggle

### 9.3 Categories of Data Subjects
- Users who have explicitly consented to marketing
- Guests who have explicitly consented to marketing

### 9.4 Categories of Personal Data
- **Identification data**: name, email address
- **Consent information**: date of consent, source (registration, guest profile)
- **Interaction data**: open rate, click rate (anonymized after 2 years)

### 9.5 Categories of Recipients
- **Internal**: Marketing team
- **External**: Email provider (e.g., Mailchimp/SendGrid - if implemented)

### 9.6 Transfers to Third Countries
- Depends on chosen email provider (SCCs required)

### 9.7 Retention Period
- **Marketing consent**: Automatically expires after 2 years (must be reconfirmed)
- **Email address**: Removed from marketing list upon opt-out
- **Interaction data**: Anonymized after 2 years

### 9.8 Technical and Organizational Measures
- Database encryption at rest
- TLS/SSL encryption
- Explicit opt-in (no pre-checked checkboxes)
- Easy opt-out link in every email
- Automatic consent expiration after 2 years
- Separate storage of marketing consent from other data
- Audit logging of consent changes

---

## Shared Processors (Sub-processors)

### Render.com (Hosting Provider)
- **Service**: Cloud hosting infrastructure
- **Location**: Frankfurt, Germany (EU)
- **Data Processing Agreement**: Yes (Render DPA)
- **Transfer**: Within EU
- **Security Measures**: ISO 27001, SOC 2 Type II

### AWS S3 (File Storage)
- **Service**: Object storage for attachments, logos, PDFs
- **Location**: eu-central-1 (Frankfurt) primary, possible US backup
- **Data Processing Agreement**: Yes (AWS DPA)
- **Transfer**: Possible to US (AWS SCCs)
- **Security Measures**: ISO 27001, SOC 2, encryption at rest

### Twilio (Telephony Services)
- **Service**: Voice AI, SMS notifications
- **Location**: US (with EU endpoints)
- **Data Processing Agreement**: Yes (Twilio DPA)
- **Transfer**: US (Twilio SCCs)
- **Security Measures**: ISO 27001, SOC 2 Type II

### OpenAI (AI Services)
- **Service**: Email analysis, transcription (Whisper)
- **Location**: US
- **Data Processing Agreement**: Yes (OpenAI DPA for enterprise)
- **Transfer**: Only anonymized data (no PII)
- **Security Measures**: SOC 2 Type II, data not used for model training (enterprise tier)

### Google OAuth / Microsoft OAuth (Authentication)
- **Service**: Single Sign-On authentication
- **Location**: Worldwide (US primary)
- **Data Processing Agreement**: Google/Microsoft DPA
- **Transfer**: US (SCCs)
- **Security Measures**: ISO 27001, SOC 2

---

## Technical and Organizational Measures (General)

### Technical Measures
1. **Encryption**:
   - TLS 1.3 for data in transit
   - AES-256 encryption at rest (database)
   - Bcrypt password hashing (workfactor 12)
   - S3 server-side encryption (SSE-S3)

2. **Access Control**:
   - Role-based access control (RBAC)
   - Multi-factor authentication for admins (required)
   - OAuth 2.0 for users (optional)
   - Session timeouts (30 minutes inactivity)

3. **Data Minimization**:
   - Automatic anonymization via cron jobs
   - No storage of credit card data (if payment implemented)
   - PII filtering for AI services

4. **Monitoring & Logging**:
   - Audit trail for all sensitive actions
   - Real-time security monitoring (Render.com)
   - Automatic alerts for unusual activity

5. **Backup & Recovery**:
   - Daily automated backups (Render.com)
   - 30-day backup retention
   - Disaster recovery plan (RTO: 4 hours, RPO: 24 hours)

### Organizational Measures
1. **Privacy by Design**:
   - Privacy impact assessments for new features
   - Data protection in development process
   - Minimal data collection

2. **Policies & Procedures**:
   - Privacy policy (published)
   - Data breach procedure (internal document)
   - Privacy request procedure

3. **Training & Awareness**:
   - Privacy onboarding for new employees
   - Annual privacy refresher training
   - Awareness campaigns

4. **Contract Management**:
   - Data processing agreements with all sub-processors
   - Annual review of DPAs
   - Register of sub-processors

5. **Incident Response**:
   - Data breach procedure (72-hour notification to DPA)
   - Security incident log
   - Contact with Data Protection Authority

---

## Review and Updates

### Review Frequency
- **Minimum**: Once per year (January)
- **Upon Changes**: New processing activities, new sub-processors, new legal bases

### Responsible for Review
- CTO / Technical Lead
- In collaboration with legal counsel (if available)

### Changelog
| Version | Date | Change | By |
|---------|------|--------|-----|
| 1.0 | 20-12-2024 | First version, all 9 processing activities documented | [NAME] |
|  |  |  |  |

---

## Appendices

1. **Privacy Policy** (externally published): `/docs/legal/privacy_policy.md`
2. **Terms & Conditions User**: `/docs/legal/t_c_new_user.md`
3. **Terms & Conditions Booking**: `/docs/legal/t_c_booking_customer.md`
4. **Data Inventory**: `/docs/privacy_compliance/DATA_INVENTORY.md`
5. **DPAs from sub-processors**: (to be downloaded and archived)

---

## Signature

**Name**: [TO BE FILLED - CTO/Legal Counsel]  
**Position**: [TO BE FILLED]  
**Date**: ____________________  
**Signature**: ____________________

---

*This document has been prepared in accordance with Article 30 GDPR and serves as an internal document for the data controller. It can be requested by the Data Protection Authority.*
