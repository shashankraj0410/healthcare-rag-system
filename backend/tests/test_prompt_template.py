from app.rag.prompt_templates import (
    MedicalPromptTemplates
)

context = """
[SOURCE 1]

Medical Topic: Achalasia

Section: Definition

Achalasia is a disorder of the esophagus that prevents normal swallowing.
"""

prompt = (
    MedicalPromptTemplates
    .medical_qa_prompt(
        context=context,
        question="What is achalasia?"
    )
)

print(prompt)