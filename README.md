# search-engine
AI-Powered Knowledge Base Search; Enrichment

# Design Decisions

- built a basic search engine kind of project which have APIs for ingesting Docs into DB
- initially added a documents with ID and testing smaller strings or sentences

# Trade - Offs
- uploading PDf of research papers and high large file testbooks for the specific learning

# running the code

# setup
- Initially setting up system by if required pythong virtual environment
    python -m venv search_engine
- then python install requiremets.txt
    pip install -r requirements.txt
- run inside api folder
    uvicorn main:app --reload
- http://127.0.0.1:8000/docs to use the interactive API UI.

# demo running

- initial setting up documents 
samples: 
ingesting post request :
{
  "doc_id": "hci_intro",
  "text": "Human-Computer Interaction (HCI) is a multidisciplinary field focused on the design and use of computer technology, emphasizing the interfaces between people (users) and computers."
}
{
  "doc_id": "hci_usability",
  "text": "Usability is a key concern in HCI, referring to how easy and efficient it is for users to achieve their goals with a system. Good usability reduces user errors and increases satisfaction."
}
{
  "doc_id": "hci_affordances",
  "text": "Affordances in HCI describe the possible actions that users can take with an object or interface, based on their perceptions. Clear affordances help users understand how to interact with digital products."
}
{
  "doc_id": "hci_feedback",
  "text": "Feedback is essential in HCI, providing users with information about what action has been performed and what has changed as a result. Effective feedback helps users feel in control."
}
{
  "doc_id": "hci_usercentered",
  "text": "User-centered design is a process in HCI that involves users throughout the design and development of a product, ensuring the final system meets their needs and preferences."
}
{
  "doc_id": "hci_prototyping",
  "text": "Prototyping is a common practice in HCI, allowing designers to create early models of a system to test ideas and gather user feedback before full-scale development."
}
{
  "doc_id": "hci_accessibility",
  "text": "Accessibility in HCI ensures that digital systems are usable by people with a wide range of abilities and disabilities, promoting inclusivity and equal access to technology."
}

POST /search 

{
  "query": "What is usability in HCI?",
  "top_k": 3
}

POST /qa

{
  "query": "Explain the importance of feedback in HCI."
}

POST / completeness (or final testing)

{
  "query": "Describe the principles of user-centered design.",
  "top_k": 2
}

# future work

- chunkify( make the data into chunks) very well using context splitting and based on IR techniques to develop in high defined version
- some score of valitdity on each document on how percentage of the context is for each query
- PDF versions to be uploaded in bulk