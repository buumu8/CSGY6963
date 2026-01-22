# Module 1

## forensic science ?

- concept of applying science to investigations
- dated 100s of years
- toxicology analysis 1700s
- fingerprint analysi mid 1800s
- DNA analysis 1980s
- used to reconstruct event s based on findings
- use scientific method to analyze evidence / validate hypothesis

## Digital forensics ?

- subset of forensic science
- deals with collection and analysis of digital evidence
- sub fields
  - disk forensics
  - memory forensics
  - mobile forensics
  - network forensics
  - intrusion forensics
- "Necessity is the mother of invention"

## Digital Evidence

- any data stored or transmitted using a computer which can support or refute a theory of how an offense occured, or that addresses critial celements of the offense, such as intent or alibi (Chisum, 1999)
- data = literal binary data: 1s and 0s

## Evidence - Direct vs. Circumstantial

- direct evidence - no ambiguity
- circumstantial evidence - requires an inference of fact.
- digital evidence - can be direct or circumstantial
  - activity on the computer

## Where is digital evidence found ?

## traditional forensic science vs. digital forensics

## examples of digital evidence

- File
  - found in hard drive, removable media etc.
  - data: content
  - metadata: timestamp
- Communication
  - SMS/E-mail/Social Media/Phone calls
- Event Records
  - logs
- Awareness
  - organizations becoming more aware of situations/incidents
    - computer intrusions
    - fraud (internal / external)
    - IP Theft
    - Physical Incidents/ altercations
- Point of view
  - the approach to the field can differ.

## Legal Authority

- permission to look at other people's data
  - court-ordered legal authority
    - subpoena - least invasive
    - search warrant - most invasive
  - consent legal authority
    - external consultant
    - in-house response

## How to handle

- chain of custody
  - stays with the evidence at all times

## Forensics Pronciples

- "_forensicall sound_" - used to describe something which embodies the generally accepted principles of forensic science.
  - Not true that if it does not alter the original evidence source in any way.
- document as much as possible

## Evidence Characteristics

- Class vs. individual
- Class - traits common to similar items
- Individual - characteristics unique to each speicific item.

## EXIF Data

- Exchangeable Image File Format
- Standard for embedding additional metadata fields in multimedia files
- Possible for massive amount of metadata to be present
- exif /home/user/file.jpg

## Evidence Authentication

- how to maintain integrity.
- fingerprint a file with hashing
- MD5, SHA1, SHA256
- file > hash function > message digest
- even small change, the hash output changes drastically

## Preserve Evidence Integrity

- Hardware write blockers
- it makes hard drive read-only
- This device monitors SATA bus
- The write blockers block all write SATA commands

## Scientific Method

- able to repeat
- need to document
- somebody else read it and is able to derive the same result.

## basics of digital forensic investigations

- once collected, need to understand what you have
- filtering and reduction can be a good first step
  - exclude non-relevant data (NIST NSRL) or non relevant data types
  - focus on user-created content
  - filter by time frame
- look for file anomalies
  - does file signature match extension?
  - is there hidden encrypted data? (entropy score)
  - is there evidence a file was moved from a different origin source?
- identify deleted / partially overwritten files

## Reconstruction

- remember, finding technical artifacts is only half the challenge
- functional reconstruction
  - understanding how systems functioned and determine their capabilities
  - if a large file was thought to be downloaded to disk within a certain time frame, was their network connection fast enough to support the theory?
- relational reconstruction
  - determine relationships between evidence - useful for network analysis and intrusion forensics
- temporal reconstruction
  - timestamps are critical during forensics analysis - allows for putting an overall picture together
  - taking pieces of evidence from different sources and collating them together, sorting by time
  - allows for an overall master timeline of activity surrounding an incident.

## Reporting

- introduction: brief background of case and short summary of findings
- evidence summary: identify what evidence was obtained and analyzed
- examination summary: identify what tools/methods used and any important discoveries
- file system examination: inventory of any relevant files/directories with supporting evidence
- analysis: describe any reconstruction methods used and their outcomes
- conclusions: summary of conclusions based on facts identified with supporting evidence
- glossary: define any key complex technical terms or concepts
- appendix: additional evidence used to reach conclusions (file lists, etc.)
