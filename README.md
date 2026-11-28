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
python3.15 -m venv .venv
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

### Proof Quiz

![quiz](./week1/proof-quiz.png)

## Week 2

This week I have learnt how to encrypt and securely transfer messages between processes through sockets.

### Sender

![sender](./week2/proof_sender.png)

### Receiver

![receiver](./week2/proof_receiver.png)
