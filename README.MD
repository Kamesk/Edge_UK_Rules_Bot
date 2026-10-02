Project = Multi Source LLM Questionaire bot, Experimenting with Various LLms. 

10 Step Questions to Understand the User_requirement and optimized to respond with temperature=01.

#Initial model GGUF TinyLlama-1.1B-Chat-v1.0 llama-2-7b-chat.ggmlv3.q8_0.,

20/08/2026 - models GGUF compared

Qwen3 14B
Qwen3 8B
Llama 3.1 8B
Gemma 3 12B
Phi-4 Mini
DeepSeek-R1 Distill 8B


#UK public Usage law for Residents.

1) Transportation
2) NHS
3) Public Hygiene.
4) TBC

Doc Source: opensource

Version 1.0:
Lightweight Edge RAG System Using Quantized Local LLMs

A fully local Retrieval-Augmented Generation (RAG) assistant designed to answer UK parking regulation queries using quantized small language models running entirely on edge hardware.

This project demonstrates how to build a modular, offline-capable AI assistant using:

Local quantized LLM (GGUF format)

FAISS vector search, PGvector, CHROMADB

Sentence-transformer embeddings

SQLite logging

Streamlit UI

Modular, component-based architecture

No external APIs. No cloud inference. Fully edge-executable.

FPN Fines:
  UK Fixed Penalty Notices - https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/218811/fixedpenaltynoticeform.doc#:~:text=Any%20fixed%20penalty%20notice%20form,out%20other%20methods%20of%20payment).

  FPN guidelines UK - https://www.gov.uk/government/publications/pig-and-beef-carcase-classification-fixed-penalty-guidance/fixed-penalty-guidance
  England Parking Laws: https://commonslibrary.parliament.uk/research-briefings/sn02235/
  Road Act Data : https://www.legislation.gov.uk/ukpga/1988/52/section/29/1992-07-01

Pedestrian Rules in UK:
  Pavement and Pedestrian Law - https://commonslibrary.parliament.uk/research-briefings/sn01170/

Transport Rules:
  UK public Bus Laws -  https://commonslibrary.parliament.uk/research-briefings/cbp-9464/
  UK train policies - https://assets.publishing.service.gov.uk/media/5a79c14b40f0b66d161ade8c/railway-byelaws.pdf

Driving Rules:
  UK driving laws and regulations Self: https://www.gov.uk/government/consultations/self-driving-vehicles-new-safety-ambition/outcome/self-driving-vehicles-new-safety-ambition-summary-of-responses-and-government-response 
  UK Highway Code driving: https://www.gov.uk/guidance/the-highway-code/signals-to-other-road-users
  UK road traffic regulations: https://researchbriefings.files.parliament.uk/documents/SN06013/SN06013.pdf
  Driving license requirements UK : https://assets.publishing.service.gov.uk/media/6603f95cf9ab41001aeea361/ins57p-information-on-driving-licences.pdf, https://researchbriefings.files.parliament.uk/documents/SN00311/SN00311.pdf
  UK speeding fines and penalties : https://researchbriefings.files.parliament.uk/documents/CBP-8737/CBP-8737.pdf

 
Version 1.2:

Visa Rules:
  UK visa application guidelines
  UK immigration rules
  UK visa types and eligibility
  UK Home Office visa regulations
  UK visitor visa rules

Observed behaviour
For the benchmark query regarding cigarette-butt penalties and appeal circumstances, the system correctly identified that the retrieved context did not contain sufficient evidence to answer the question.
The generated response therefore followed a grounded-answer / abstention behaviour rather than inventing information.
Retrieved sources included:
- Parking fines and penalty charge notices_ Paying a ticket - GOV.UK.pdf
- Parking.pdf
- Fixed Penalty Guidance - GOV.UK.pdf
Baseline observation
The current benchmark shows that the dominant latency components are:
Reranking    → 24.11 s  (~42.8%)
LLM          → 29.71 s  (~52.8%)
Dense search →  2.46 s  (~4.4%)
Other        → ~0.01 s

Therefore, the current performance bottleneck is primarily in reranking and local LLM inference, rather than sparse retrieval or RRF fusion.
Baseline: ~56.3 seconds end-to-end per query.

This benchmark serves as the baseline for subsequent optimization of the PHI4.



Healthcare Rules:
  NHS registration process
  Healthcare access for non-residents
  UK health insurance requirements
  Emergency services UK
  UK GP registration for new residents

Accommodation Rules:
  UK tenancy rights and obligations
  UK housing regulations
  Council tax guidelines
  Renting property in the UK
  Landlord responsibilities UK

  Version 1.3:

Employment Rules:
  UK work visa requirements
  UK employment laws for foreign workers
  National Insurance number application
  UK minimum wage laws
  UK worker rights and protections

Education Rules:
  UK school admission process
  Student visa regulations UK
  UK university application process
  Tuition fees and funding for international students
  UK education system overview

Banking and Finance:
  UK bank account opening process
  UK tax system for residents
  Sending money abroad from UK
  Credit and debit card usage in UK
  UK currency exchange regulations

  Versino 1.4:

Consumer Rights:
  UK consumer protection laws
  Return and refund policies UK
  Shopping regulations UK
  Utility bills regulations UK
  Mobile phone contracts and SIM cards UK

Cultural and Social Norms:
  UK social etiquette
  Public behavior laws UK
  UK anti-discrimination laws
  Freedom of speech and expression UK
  UK public holiday regulations

Safety and Security:
  UK crime prevention tips
  UK police contact and reporting
  UK fire safety regulations
  Personal safety advice UK
  Emergency contacts UK

Environmental Regulations:
  UK recycling and waste management rules
  Energy-saving tips UK
  UK water usage regulations
  Environmental protection laws UK
  Green initiatives in the UK 
