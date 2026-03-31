# The Cuckoo's egg

by Cliff Stoll

# Acknowledgements

- How do you spread the word when a computer has a security hole?

# 1

- not a computer wizard - just an astronomer
- prefer unventilated office - can sleep without eyes
- neighbors offices: Wayne Grave and Dave Cleveland (System Engineer)
- Wayne likes Vax computers
- Dave likes others
- 4000 employees -> 1000 uses main computers
- 1000 accounts was tallied daily, and ledgers kept inside the computer...our bookkeeping had to be accurate, so we kept track of every page printed, every block of disk space, and every minute of processor time. A separate computer gathered these statistics and sent monthly bills to laboratory departments. => A LOG/ SIEM??
- accounting program -> unbalance books
- two independent accounting systems
  - the ordinary unix accounting software just stored the timestamped records into a file
  - 2nd accounting system which kept more detailed records of who was using the computer.
- Summer student hodgepodge
  - 4 steps
  - output two accounting files, kept in parallel by different programs, ought to give the same answer
  - culprit was the round-off error
  - proof this by analyzing how the programs worked, or by testing them with different data.
- Cliff wrote analysis program
  - First program gave valid result
  - Second program also fine
  - Third program also fine
  - All fine
- a user called Hunter didn't have a valid billing adress.
- Someone had screwed up when adding a user to our system
- 75 cents problem
  - <code review>
  - <log>

# 2

- his lab access control using only password
- wyvern is not a typical creature
- guest / guest credentials lead to public files access
- privilege user (able to read) vs. superuser
- Someone breaks into our system, finds the master keys, grants himself privileges, and becomes a super-user hacker. Who? How? From where? And, mostly why?

# 3

- Marv Atchley: the new boss
- Roy Kerth (55): the division head - hate computing
- Paul Murray: cables guy
- keylogger? on 50 terminals (borrowed)

# 4

- Found communications over Tymnet, a no noise interconnected system.
- hacker got privilege escaltion (analogous to cuckoo'egg hatched)
- using a cron job? (atrun)
- using a flaw in Gnu-Emacs editor (made by Richard Stallman)
- Cliff watch every steps to keylogging.
- hacker tried to lateral movements by exposed username/password on client emails

# 5

- speculations on scope of damages by attacker
- either viruses, logic bomb etc.
- the boss shut down all network connections for the day and demanded the capture of the culprits by any means.

# 6

- Three weeks to catch the intruder
- Dave help implement Watchdog program in C
- deploy the software on an untouch system
- honeytrap?? (no)
- hacker logged in
  - listed active users
  - scanned running processes (ps -axu usually but hacker use ps -eafg)
  - used rlogin command
  - sured no one watching him
  - listed password file (encrypted)
  - failed priviledge escalation
- almost forgot to contact Tymnet
- Found hackers in Oakland (just 3miles shy from Berkeley)

# 7

- consulted with FBI - failed
- consulted with District Attorney - ongoing
- Dave suggested our culprit was not from Berkeley
- Back then there were no shadow files. So all encrypted passwords still stored inside /etc/password
- Wayne seriously thought there was no way that anyone could decrypt those passwords (what about dictionary attack?)

# 8

- cross to Milnet
- Unix -> Internet -> Milnet (DoD's network)
- Army base in Anniston, Alabama
- Hunter was there for months
- He got privilege escaltion using GNU-EMAC as well
- He used Hedges as password
- Cliff tossed around H words to find hunter's real identity

# 9

- another suspects?
- 6 figures password - a very bad one for the present day
- the computer hangs up after a few log-in failures.
- Attacker used Kermit, a single standard to exchange files
- Attacker inserted a trojan horse to acquire user's passwords as a background task
- Still, hacker used AT&T Unix
- His attempt failed
- As of now, the suspect was either from Alabama or Oakland

# 10

- Lee Cheng @ Pac Bell call trace - still waiting for court order
- Sandy episodes with the polices

# 11

- Was it entirely from outside? Not an insider job?
- first phone traced - failed
- Hacker alerted by sysops (Paranoid)
- 5906MCLN (Virginia)
- Hacker was there for two hours before Cliff was alerted
- The hacker used several others account before Sventek
  - Elissa Mark (sabbatical) - hacker used same Gnu-Emacs trick
  - Rodger Goran (long departed - password erased)
  - Whiteberg (long departed)
- Hacker used accounts that hadn't been used in a long time.
- <Unused accounts>
- Hack can get pass DBS Trapdoor encryption
- <Robbing the dead> : stole old accounts that weren't used anymore

# 12

- Arpanet = Milnet (Military) + Arpanet (University Research)
- Gateway let traffic flow between them
- Hacker searched White Sands (WSMR)
- Hacker tried guessing passwords as guest, visitor, root, system
- Nancy suggested to talk with Air Force Office of Special Investigations
- Conference with Airforce Special Officers

# 13

- 5906MCLN line 427
- to confirm with a short drop-out
- They traced the right line in Virginia, but had to wait for the phone number

# 14

- hacker switched between accounts and search through mails
- hacker then telnet to NIC again and whois CIA
- Talked with one of the listed CIA

# 15

- CIA came
- The attacker was accustomed to AT7T Unix, so he's not from around Berkeley. Perhaps he's a high school student. He's paranoid, always looking over his shoulder, yet patient, and not very creative.
- Dockmaster was run by the NSA
- CIA saw the severity of the situation but couldn't do anything.

# 16

- Don't try to be a cop, be a scientist. Research the connections, the techniques, the holes. Apply physical principles. Find new methods to solve problems. Compile statistics, publish your results, and only trust what you can prove. But don't exclude improbable solutions-keep your mind open.
- Dead ends are illusory. When did you ever let a 'Do Not Enter' sign keep you away from anything? Go around the brick walls. When you can't go around, climb over or dig under. Just don't give up!

# 17

- count time to distance
- may be from the moon

# 18

- shared with a guy from Stanford
- Stanford Hacker news exposed
- Anniston couldn't wait any more time, they changed passwords but forgot one
- Hacker kept thier track on a .d file

# 19

- it's close to halloween
- hacker changed passwords one by one to lblhack.
- turned out jaeger was a German word for Hunter
- Benson and Hedges were cigarette brand

# 20

- it's a Halloween
- Breaking into a California computer isn't a crime in Virginia
- Not the same hacker that attacked Stanford (judged by the search term: Pink Floyd)
- The hacker wasn't from the West Coast (Stanford hacker news was in the West Coast)
- hacker went telnet to Elxsi, with uucp/uucp (priviledge)
- he wrote a pager program

# 22

- at the library
- law regulating telephone traces
- 2 astronomer pals suggested call rall combination of number
- Mitre Incorporated at 703/448-1060
- Mitre in Massachusetts but also had a branch in Virginia. McLean, Virginia
- The CIA headquarter was in McLean

# 23

- called CIA, FIB again, not good
- called Air Force, great
- Airforce narc called back

# 24

- Stanford hacker was a high school student name Knute Sears
- Cliff had a hunch to break into MITRE

# 25

- connected via Mitre and to Berkeley
- found that someone has set Trojan horse in the Mitre's Aerovax network
- means hacker can be anywhere
- checked Mitre's phone bills, using <correlation analysis> to compare phone calls, you look at things that occur close together in time, and try to find the probability that they're somehow connected.
- Hacker broke into more than six, and possibly a dozen
- Norfolk, Oak Ridge, Omaha, San Diego, Pasadena, Livermore, and Atlanta

# 26

- learned that hacker not only knew UNIX system well, he also knew how to break into Vax VMS systems
- Vax-VMS default accounts
  - SYSTEM/MANAGER
  - FIELD/SERVICE
  - USER/USER
- so the hacker had experiences, not a high schooler
- but he didn't know Berkeley Unix

# 27

- hacker came back for 2 minutes after quiet for a month

# 28

- analyzing hacker hack time
- on average hacker showed up at noon, Pacific time.
- Was hacker from Europe?

# 29

- Had more proofs that hacker might hack from Europe

# 30

- Hacker was traced back to West Germany

# 31

- Yet again, the hacker was traced back to Germany

# 32

- Listened to Canadian hacked experences
- Fermilab in Illinois was hacked by German Chaos Club - Hagbard and Pengo
- Stanford experienced similarity - Hagbard, Zombie, Pengo
- Those hackers were vandals and proficient in VMS, not UNIX
- Talked with FBI, CIA and NSA

# 33

- The address belongs to a computer in Bremen, a port city in northern Germany
- The hacker hacked Ballistic and White sands too
- The computer was at university of Bremen

# 34

- Dial-in from Hannover, not Bremen

# 35

- German wanted FBI order to issue search warrant

# 36

- new year past
- FBI agent was pulled out from the case
- Cliff almost gave up
- Pentagon's Optimis database - hacker searched about Nuclear

# 37

- Hacker visited Air Force Systems Command, Space Division using password Field/Service (a privileged account)
- Hacker was from University of Karlsruhe, today
- another failed traced to Hannover

# 38

- Bevatron lab hacked
- Martha couldn't torelate this anymore

# 39

- FBI shut down case
- The boss said continue untie DOE back out
- CIA agent talked FBI back on track?
- University of Bremen was willing to cooperate but who's going to pay?
- more difficult to trace in Hannover

# 40

- Martha suggested plant a secret document <a Honeytrap?>
- Claudia suggested write a form letter <phishing?>
- the purpose to give hacker something to focus for a couple of hours.
- Decoy character? - Barbara Sherwin based of real astronomer, Barbara Shaefer
- Cliff used lab members addresses for mailing list but he flip
  - Mr. to Lieutenant
  - Mrs. to Captain.
  - Dr. to Colonel
  - Professor to General
- Strategic Information Network Group - STING
- Martha prefered SDINET instead

# 41

- boss approval
- other entities didn't want to have anything to do with it, yet, nobody blocked the idea
- role play as Barb Sherwin to lure hacker
- hacker caught the hook
- Today, the cuckoo laid its eggs in the wrong nest!

# 42

- able to traced back down to the last two digits
- Martha came to the lab help inventing more SDI files
- Hacker in Fort Buckner (Okinawa)
- Bundespost finally had the phone number

# 43

- hacker went toNavy Coastal Systems Center in Panama City, Florida
- hacker used backdoor password for the Ingres Database (Ingres/Ingres)

# 44
- Still waiting to catch the hacker
- Slip a logic bomb into the development software <supply chain vulnerability?>
- German police extended scope of this case

# 45
- a gathering
- idea of clearinghouse
- no one responsible

# 46
- Fight with Laurie
- tell people the truth, and they'll respect your need for secrecy
- Steve White visited

# 47
- Guess Password (Bruteforce)
- <Password Cracking> using a dictionary
- He could find anyone's password, so long as it was an English word
    - would take a day for Vax
    - a month for IBM
    - an hour for Cray supercomputer 
- Cliff knew hacker type of machine by the cracking time

# 48
- meeting at NSA and CIA

# 49
- a letter arrived from Pittsburgh
- Cliff sister pointed that the name of sender was hungarian.

# 50
- Hacker looked for the X-preserve hole in the VI-editor - Patched a year before
- 9 months elapse

# 51
- last accessed as Sventek

# 52
- finally after ten months
- June 23, arrest warrants were issued
- German Police busted hacker apartment
- Changed Berkeley Tymnet passwords and patched the hole in the Gnu-Emacs editor
- All users were asked to change password (one that's not in the dictionary)

# 53
- Learned about hole in VMS
- Chaos Club's relationship to the hacker?
- I knew the whats and the hows. I wanted to know the who's and whys.

# 54
- the end of August marked a year first detected
- it was two months after finally nailed him in Hannover
- January marked six months since the hacker had been busted.
- Press Conference at Berkeley

# 55
- The Chaos Club's story

# 56
- Closure

# References
- Cuckoo Egg
- The KGB, the computer and me (1990)https://www.youtube.com/watch?v=vW8YBrH4Q6o
- Stalking the Wily