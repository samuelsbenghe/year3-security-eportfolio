# Networks and Systems Security - EPortfolio

## Some choices I made and why

| Choice                               | Reason                                                                                                                                                               |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hosting on GitHub                    | GitHub is a great choice for my eportfolio as every week's work is code heavy, and I have a lot of experience making and maintaining repositories accross the years. |
| Writing documentation as a README.md | The easiest way to write and read the documentation is by viewing it together with the rest of the work on GitHub. No need to download a separate PDF.               |
| additional choice                    | additional reason                                                                                                                                                    |

## How to run

### Python Weeks

At the root of the repository there is a requirements.txt file. Idealy use python3.12 or newer to make a venv at the root of the repo and use this environment to run the code in weeks containing python code

```sh
python3.14 -m venv .venv
```

Followed by activating the environment

```sh
./.venv/Scripts/Activate.ps1
```

And then installing the required packages from the requirements.txt file in the root folder.

```sh
pip install -r requirements.txt
```

## Week 1

This week I installed VSCode and setup python. I also filled out the introduction to python notebook in the week1 folder. During the week 1 seminar we also answered a series of questions related to cybersecurity to test what we know ([PDF](./week1/1-seminar-answers.pdf)).

### Proof Notebook

![init](./week1/proof-notebook.png)

### Proof Quiz Week 1

![quiz](./week1/proof-quiz.png)

## Week 2

This week I have learnt how to encrypt and securely transfer messages between processes through sockets.

### Sender

![sender](./week2/proof_sender.png)

### Receiver

![receiver](./week2/proof_receiver.png)

### Proof Quiz Week 2

![quiz](./week2/proof_quiz.png)

## Week 3

Week 3 I explored password strengths and weaknesses, password encryption, salting, peppering and 2FA+OTP.

### Section 1: Discussion Points

Run `python strength_analysis.py`

### Section 2: Don't Store Passwords, Store Hashes

Run `python hashing.py`

### Section 3: Salt and Pepper

Run `python hashing2.py`

### Section 4: Implementing Two-Factor Authentication (2FA)

Run `python 2fa.py`

### Proof Quiz Week 3

![quiz](./week3/proof-quiz.png)

## Week 4

During this week I have gained experience in hashing files to detect and ensure file authenticity.

### Proof Quiz Week 4

![quiz](./week4/proof-quiz.png)

## Week 5

During week 5, I have used python and python notebooks to scan websites (websites that i own or have permission to scan)

Run the following command to "attack":
(ensure you are in the week5 folder, with the .venv environment activated)

```sh
python attack.py
```

### Proof of Vulnerability Scanner working

![scanner](./week5/proof-scannner.png)

### Proof Quiz Week 5

![quiz](./week5/proof-quiz.png)

## Week 6

In week 6 I have done a lot of experimenting with inspecting executable files using yara and pefile. I also used procmon to inspect DLLs required by executables, as well as the process stack.

### Proof Hash

![proof](./week6/proof-hash.png)

### Proof String

![proof](./week6/proof-string.png)

### Proof PE Header

![proof](./week6/proof-peheader.png)

### Proof YARA

![proof](./week6/proof-yara.png)

### Proof Full

![proof](./week6/proof-full.png)

## Week 7

### Proof WHOIS

![proof](./week7/proof-whois.png)

### Proof Black Box

![proof](./week7/proof-blackbox.png)

### Proof Port Scanner

![proof](./week7/proof-portscanner.png)

### Proof Nmap Scanner

![proof](./week7/proof-nmap.png)

### Proof Quiz Week 7

![quiz](./week7/proof-quiz.png)

## Week 8

No lab for week 8 but there is a quiz!

### Proof Quiz Week 8

![quiz](./week8/proof-quiz.png)

## Week 9

During week 9 I have learnt hot to locally host models on my device, run commands and also how to spin up processes to already loaded models and rewrite the instructions. This can make the model leak it's previous instructions as well as give false information or leak system information.

### Proof Deployment

![proof](./week9/proof-deploy.png)

### Proof Exploring Key Injection

![proof](./week9/proof-injection.png)

### Proof Data Poisoning

![proof](./week9/proof-datapoison.png)

### Proof Model Inversion

![proof](./week9/proof-modelinversion.png)

### Proof Model Extraction

![proof](./week9/proof-modelextraction.png)

### Proof Quiz Week 9

![quiz](./week9/proof-quiz.png)
