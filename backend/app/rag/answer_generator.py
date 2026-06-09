from typing import Dict

from app.rag.context_builder import (
    ContextBuilder
)

from app.rag.gemini_service import (
    GeminiService
)

from app.rag.prompt_templates import (
    MedicalPromptTemplates
)

from app.rag.query_router import (
    QueryRouter
)

from app.rag.query_classifier import (
    QueryClassifier
)

from app.rag.entity_extractor import (
    EntityExtractor
)

from app.utils.logger import (
    logger
)

from app.vectorstore.retriever import (
    MedicalRetriever
)
from app.rag.symptom_extractor import (
    SymptomExtractor
)

from app.rag.query_expander import (
    QueryExpander
)



from app.rag.reranker import (
    MedicalReranker
)

from app.rag.safety_classifier import (
    SafetyClassifier
)

from app.rag.safety_responses import (
    SafetyResponses
)

from app.rag.query_rewriter import (
    QueryRewriter
)

from app.rag.conversation_memory import (
    memory
)

class AnswerGenerator:
    """
    End-to-end RAG answer generation.

    Routes:

    Disease Questions
        ↓
    Entity Extraction
        ↓
    Section Detection
        ↓
    Filtered Retrieval
        ↓
    Gemini

    Symptom Questions
        ↓
    Semantic Retrieval
        ↓
    Gemini

    Emergency Questions
        ↓
    Immediate Safety Response
    """

    def __init__(
        self,
        retriever: MedicalRetriever,
        context_builder: ContextBuilder,
        gemini_service: GeminiService,
        entity_extractor: EntityExtractor
    ):

        self.retriever = retriever

        self.context_builder = (
            context_builder
        )

        self.gemini_service = (
            gemini_service
        )

        self.router = (
            QueryRouter()
        )

        self.query_classifier = (
            QueryClassifier()
        )

        self.entity_extractor = (
            entity_extractor
        )
        
        self.symptom_extractor = (
            SymptomExtractor()
        )
        
        self.query_expander = (
            QueryExpander()
        )

        self.reranker = (
           MedicalReranker()
        
        )
           
        self.safety_classifier = (
            SafetyClassifier()
        )

        self.query_rewriter = (
            QueryRewriter()
        )

    def _build_sources(
        self,
        retrieved_chunks
    ):

        seen = set()

        sources = []

        for chunk in retrieved_chunks:

            source_key = (
                chunk["entry_name"],
                chunk["section"]
            )

            if source_key in seen:
                continue

            seen.add(source_key)

            sources.append(
                {
                    "entry_name":
                        chunk["entry_name"],

                    "section":
                        chunk["section"],

                    "pages":
                        (
                            f"{chunk['start_page']}"
                            f"-"
                            f"{chunk['end_page']}"
                        ),

                    "similarity":
                        chunk["similarity"]
                }
            )

        return sources

    def answer(
        self,
        question: str,
        top_k: int = 5
    ) -> Dict:

        logger.info(
            f"Generating answer for: "
            f"{question}"
        )
        
        
        question = self.query_rewriter.rewrite(
            question
        )
        
        logger.info(
            f"Rewritten question: "
            f"{question}"
        )
        
        
        safety_result = (
            self.safety_classifier
            .check(question)
        )
        
        if not safety_result["safe"]:
            
            return {
                "question": question,
                "query_type": "safety",
                "detected_section": None,
                "detected_entity": None,
                "answer": SafetyResponses.get_response(
                    safety_result["category"]
                ),
                "safety_category": safety_result["category"],
                "sources": []
            }

        query_type = (
            self.query_classifier
            .classify(
                question
            )
        )

        logger.info(
            f"Query type: "
            f"{query_type}"
        )

        # ==================================
        # Emergency Route
        # ==================================

        if query_type == "emergency":

            logger.warning(
                "Emergency query detected"
            )

            return {
                "question": question,
                "query_type": query_type,
                "detected_section": None,
                "detected_entity": None,
                "answer": (
                    "This may require urgent "
                    "medical attention. "
                    "Please seek immediate "
                    "medical care or contact "
                    "emergency services."
                ),
                "sources": []
            }

        # ==================================
        # Other Route
        # ==================================

        if query_type == "other":

            return {
                "question": question,
                "query_type": query_type,
                "detected_section": None,
                "detected_entity": None,
                "answer": (
                    "This system is intended "
                    "for medical questions."
                ),
                "sources": []
            }

        # ==================================
        # Symptom Route
        # ==================================

        if query_type == "symptom":

            logger.info(
                "Executing symptom route"
            )
            
            extraction = (
                self.symptom_extractor
                .extract(
                    question
                )
            )
            
            expanded_query = (
                self.query_expander
                .expand(
                    extraction
                )
            )
            
            logger.info(
                f"Expanded query: "
                f"{expanded_query}"
            )

            retrieved_chunks = (
                self.retriever.retrieve(
                    query=expanded_query,
                    top_k=10,
                    section="Symptoms"
                )
            )
            
            # reranking
            
            retrieved_chunks = (
                self.reranker.rerank(
                    chunks=retrieved_chunks,
                    extraction=extraction
                )
            )
            
            retrieved_chunks = retrieved_chunks[:5]
            
            

            if not retrieved_chunks:

                logger.warning(
                    "No symptom context found"
                )

                return {
                    "question": question,
                    "query_type": query_type,
                    "detected_section": None,
                    "detected_entity": None,
                    "answer": (
                        "I could not find "
                        "relevant information "
                        "in the medical "
                        "knowledge base."
                    ),
                    "sources": []
                }

            context = (
                self.context_builder
                .build_context(
                    retrieved_chunks
                )
            )

            prompt = (
                MedicalPromptTemplates
                .symptom_rag_prompt(
                    context=context,
                    question=question
                )
            )

            try:

               answer = (
                   self.gemini_service
                   .generate(
                       prompt
                   )
               )

            except Exception as e:

                   logger.error(
                       f"LLM generation failed: {e}"
                   )
               
                   answer = (
                       "I found relevant medical "
                       "information, but the AI "
                       "response service is currently "
                       "unavailable. Please review "
                       "the retrieved sources below."
                   )

            return {
                "question": question,
                "query_type": query_type,
                "symptom_extraction": extraction,
                "detected_section": None,
                "detected_entity": None,
                "answer": answer,
                
                "sources":
                    self._build_sources(
                        retrieved_chunks
                    )
            }

        # ==================================
        # Disease Route
        # ==================================

        section = (
            self.router.detect_section(
                question
            )
        )

        entity = (
            self.entity_extractor
            .extract_entity(
                question
            )
        )
        logger.info(
             f"Entity after rewrite: {entity}"
        )
        logger.info(
            f"Detected entity: "
            f"{entity}"
        )

        logger.info(
            f"Detected section: "
            f"{section}"
        )

        retrieved_chunks = (
            self.retriever.retrieve(
                query=question,
                top_k=top_k,
                section=section,
                entry_name=entity
            )
        )
        
        logger.info(
           f"Retrieved chunk count: "
           f"{len(retrieved_chunks)}"
        )

        if not retrieved_chunks:

            logger.warning(
             f"No chunks found for "
             f"question: {question}"
         )
    
            return {
             "question": question,
             "query_type": query_type,
             "detected_section": section,
             "detected_entity": entity,
             "answer": (
                 "I could not find "
                 "relevant information "
                 "in the medical "
                 "knowledge base."
             ),
             "sources": []
         }


        entity_to_save = entity

        if (
            not entity_to_save
            and retrieved_chunks
        ):

           entity_to_save = (
                retrieved_chunks[0][
                    "entry_name"
                ]
            )

        if entity_to_save:

         memory.save_entity(
             entity_to_save
         )

        context = (
            self.context_builder
            .build_context(
                retrieved_chunks
            )
        )

        prompt = (
            MedicalPromptTemplates
            .medical_qa_prompt(
                context=context,
                question=question
            )
        )

        try:

           answer = (
               self.gemini_service
               .generate(
                   prompt
               )
           )

        except Exception as e:

          logger.error(
              f"LLM generation failed: {e}"
          )
      
          answer = (
              "I found potentially relevant "
              "medical information, but the "
              "AI response service is "
              "currently unavailable. "
              "Please review the retrieved "
              "sources below."
          )
        return {
            "question": question,
            "query_type": query_type,
            "detected_section": section,
            "detected_entity": entity,
            "answer": answer,
            "sources":
                self._build_sources(
                    retrieved_chunks
                )
        }