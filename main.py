#!/usr/bin/env python3
"""
Self-Evolving Educational Ecosystem - Llama-Based Adaptive Learning
Educational system that continuously adapts content, methods, and assessments
Author: Pranay M
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown
import json
from datetime import datetime
from typing import List, Dict

console = Console()

SUBJECTS = ["Mathematics", "Science", "Language Arts", "History", "Programming", 
            "Critical Thinking", "Creative Arts", "Life Skills"]

LEARNING_MODALITIES = ["visual", "auditory", "kinesthetic", "reading/writing", "multimodal"]


class EvolvingEducationalEcosystem:
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.curriculum_version = 1.0
        self.learning_outcomes = []
        self.content_library = {}
        self.assessment_bank = {}
        self.evolution_history = []
    
    def analyze_learning_outcomes(self, outcome_data: str) -> dict:
        prompt = f"""Analyze learning outcomes to identify patterns and improvement opportunities.

Outcome Data:
{outcome_data}

Return JSON:
{{
    "outcome_analysis": {{
        "success_patterns": [
            {{
                "pattern": "description",
                "frequency": "how often observed",
                "conditions": ["enabling conditions"],
                "replicability": "high/medium/low"
            }}
        ],
        "struggle_patterns": [
            {{
                "pattern": "description",
                "affected_learners": "percentage",
                "root_causes": ["identified causes"],
                "intervention_needed": "type of help"
            }}
        ],
        "unexpected_findings": ["surprising observations"]
    }},
    "content_effectiveness": {{
        "high_performing_content": ["content that works well"],
        "underperforming_content": ["content needing revision"],
        "engagement_levels": {{"high": [], "medium": [], "low": []}}
    }},
    "method_effectiveness": {{
        "successful_methods": ["what teaching methods work"],
        "ineffective_methods": ["what doesn't work"],
        "context_dependencies": ["when methods work best"]
    }},
    "assessment_insights": {{
        "valid_assessments": ["assessments measuring well"],
        "problematic_assessments": ["assessments needing review"],
        "predictive_power": "how well assessments predict mastery"
    }},
    "adaptation_recommendations": [
        {{
            "area": "content/method/assessment",
            "recommendation": "what to change",
            "priority": "high/medium/low",
            "expected_impact": "predicted improvement",
            "implementation": "how to implement"
        }}
    ],
    "emerging_knowledge_gaps": ["new topics to add"],
    "evolution_triggers": ["signals that system should adapt"]
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.learning_outcomes.append(result)
        return result
    
    def evolve_curriculum(self, current_curriculum: dict, feedback: dict) -> dict:
        prompt = f"""Evolve the curriculum based on learning outcomes and feedback.

Current Curriculum:
{json.dumps(current_curriculum, indent=2)[:1500]}

Feedback and Outcomes:
{json.dumps(feedback, indent=2)[:1500]}

Return JSON:
{{
    "evolution_summary": {{
        "version": {self.curriculum_version + 0.1},
        "evolution_type": "minor/moderate/major",
        "changes_made": "overview of changes"
    }},
    "content_evolutions": [
        {{
            "original": "what was there",
            "evolved": "what it became",
            "rationale": "why changed",
            "evidence_base": "supporting data"
        }}
    ],
    "method_evolutions": [
        {{
            "original_method": "old approach",
            "new_method": "evolved approach",
            "target_learners": "who benefits",
            "implementation_guide": "how to use"
        }}
    ],
    "assessment_evolutions": [
        {{
            "original": "old assessment",
            "evolved": "new assessment",
            "validity_improvement": "how it's better",
            "fairness_considerations": "equity aspects"
        }}
    ],
    "new_additions": {{
        "topics": ["newly added topics"],
        "methods": ["new teaching methods"],
        "resources": ["new resources"]
    }},
    "deprecations": {{
        "removed": ["what's removed"],
        "reasons": ["why removed"]
    }},
    "personalization_improvements": {{
        "new_pathways": ["added learning paths"],
        "adaptive_features": ["new adaptations"],
        "accessibility": ["accessibility improvements"]
    }},
    "validation_plan": {{
        "a_b_tests": ["planned tests"],
        "metrics": ["success measures"],
        "rollback_criteria": ["when to revert"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        result = self._parse_json(response['message']['content'])
        self.curriculum_version += 0.1
        self.evolution_history.append(result)
        return result
    
    def generate_adaptive_content(self, topic: str, learner_profile: dict) -> dict:
        prompt = f"""Generate personalized educational content.

Topic: {topic}
Learner Profile:
{json.dumps(learner_profile, indent=2)}

Return JSON:
{{
    "content_package": {{
        "title": "content title",
        "topic": "{topic}",
        "personalization": {{
            "adapted_for": "learner characteristics",
            "difficulty": "matched difficulty",
            "modality": "preferred learning style"
        }}
    }},
    "learning_objectives": [
        {{
            "objective": "what learner will achieve",
            "bloom_level": "remember/understand/apply/analyze/evaluate/create",
            "measurable_outcome": "how to verify"
        }}
    ],
    "content_sections": [
        {{
            "section": "section name",
            "content": "educational content",
            "duration": "estimated time",
            "activities": ["learning activities"],
            "multimedia": ["suggested media"],
            "differentiation": {{
                "for_struggling": "scaffolded version",
                "for_advanced": "extension activities"
            }}
        }}
    ],
    "practice_opportunities": [
        {{
            "exercise": "description",
            "type": "drill/application/creative",
            "feedback_type": "immediate/delayed",
            "hints_available": true
        }}
    ],
    "formative_checks": [
        {{
            "check_point": "where in content",
            "question": "check question",
            "success_criteria": "what indicates understanding",
            "remediation_path": "if struggling"
        }}
    ],
    "connections": {{
        "prerequisites": ["prior knowledge needed"],
        "extensions": ["where to go next"],
        "cross_curricular": ["connections to other subjects"]
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def design_adaptive_assessment(self, learning_objectives: List[str], 
                                   assessment_type: str = "formative") -> dict:
        prompt = f"""Design an adaptive assessment.

Learning Objectives: {json.dumps(learning_objectives)}
Assessment Type: {assessment_type}

Return JSON:
{{
    "assessment_design": {{
        "type": "{assessment_type}",
        "adaptive_features": ["how it adapts"],
        "estimated_duration": "minutes"
    }},
    "question_bank": [
        {{
            "question_id": 1,
            "question": "question text",
            "type": "multiple_choice/open_ended/performance",
            "difficulty": "easy/medium/hard",
            "objective_measured": "which objective",
            "correct_answer": "answer",
            "rubric": "if open-ended",
            "common_misconceptions": ["errors to watch for"],
            "next_if_correct": "harder question",
            "next_if_incorrect": "easier/remedial question"
        }}
    ],
    "adaptive_pathways": {{
        "mastery_path": ["sequence for demonstrating mastery"],
        "struggling_path": ["sequence for those needing help"],
        "standard_path": ["default sequence"]
    }},
    "scoring": {{
        "method": "item response theory/percent correct/growth",
        "proficiency_levels": ["below/approaching/meeting/exceeding"],
        "cut_scores": {{"approaching": 60, "meeting": 75, "exceeding": 90}}
    }},
    "feedback_generation": {{
        "immediate_feedback": ["for each response"],
        "summary_feedback": ["end of assessment"],
        "growth_feedback": ["compared to previous performance"]
    }},
    "validity_evidence": {{
        "content_validity": "how aligned to objectives",
        "fairness_review": "equity considerations",
        "accessibility": "accommodations available"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def integrate_emerging_knowledge(self, new_knowledge: str, field: str) -> dict:
        prompt = f"""Integrate emerging knowledge into the educational ecosystem.

New Knowledge:
{new_knowledge}

Field: {field}

Return JSON:
{{
    "knowledge_analysis": {{
        "summary": "what the new knowledge is",
        "significance": "why it matters",
        "reliability": "how well established",
        "curriculum_relevance": "how relevant to education"
    }},
    "integration_plan": {{
        "affected_topics": ["existing topics to update"],
        "new_topics_needed": ["topics to create"],
        "deprecated_content": ["outdated content to revise"]
    }},
    "content_updates": [
        {{
            "topic": "topic name",
            "current_content": "summary of current",
            "updated_content": "how it should change",
            "transition_plan": "how to update smoothly"
        }}
    ],
    "prerequisite_changes": {{
        "new_prerequisites": ["new foundational knowledge"],
        "removed_prerequisites": ["no longer needed"]
    }},
    "assessment_updates": {{
        "new_questions_needed": ["question topics"],
        "obsolete_questions": ["to remove"],
        "validity_recheck": ["assessments to validate"]
    }},
    "teacher_preparation": {{
        "professional_development": ["PD topics needed"],
        "resources": ["teacher resources to create"],
        "timeline": "implementation schedule"
    }},
    "rollout_strategy": {{
        "phase_1": "initial rollout",
        "phase_2": "broader implementation",
        "monitoring": "how to track success"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def personalize_pathway(self, learner_data: dict, goals: List[str]) -> dict:
        prompt = f"""Create a personalized learning pathway.

Learner Data:
{json.dumps(learner_data, indent=2)}

Learning Goals: {goals}

Return JSON:
{{
    "learner_profile": {{
        "strengths": ["identified strengths"],
        "growth_areas": ["areas to develop"],
        "learning_style": "preferred modality",
        "pace": "fast/moderate/measured",
        "interests": ["personal interests to leverage"]
    }},
    "personalized_pathway": {{
        "pathway_name": "custom name",
        "duration": "estimated completion time",
        "milestones": [
            {{
                "milestone": "achievement point",
                "target_date": "when",
                "success_criteria": "how measured"
            }}
        ]
    }},
    "module_sequence": [
        {{
            "module": "module name",
            "personalization": "how adapted for learner",
            "estimated_time": "hours",
            "alternative_if_struggling": "backup option",
            "extension_if_excelling": "enrichment"
        }}
    ],
    "support_structures": {{
        "scaffolding": ["supports built in"],
        "intervention_triggers": ["when to provide help"],
        "acceleration_triggers": ["when to move faster"]
    }},
    "engagement_strategies": {{
        "motivation_approaches": ["how to keep engaged"],
        "interest_integration": ["connecting to interests"],
        "choice_opportunities": ["where learner can choose"]
    }},
    "progress_monitoring": {{
        "checkpoints": ["regular assessment points"],
        "adjustment_protocol": "how pathway adapts",
        "communication_plan": "updates to learner/parents"
    }}
}}"""

        response = ollama.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return self._parse_json(response['message']['content'])
    
    def _parse_json(self, content: str) -> dict:
        try:
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(content[start:end])
        except:
            pass
        return {"raw_response": content}


def display_menu():
    table = Table(title="📚 Self-Evolving Educational Ecosystem", show_header=True)
    table.add_column("Option", style="cyan", width=6)
    table.add_column("Feature", style="green")
    table.add_column("Description", style="white")
    
    table.add_row("1", "Analyze Outcomes", "Analyze learning outcomes")
    table.add_row("2", "Evolve Curriculum", "Evolve based on feedback")
    table.add_row("3", "Generate Content", "Create adaptive content")
    table.add_row("4", "Design Assessment", "Create adaptive assessments")
    table.add_row("5", "Integrate Knowledge", "Add emerging knowledge")
    table.add_row("6", "Personalize Path", "Create learner pathway")
    table.add_row("7", "View Evolution", "See evolution history")
    table.add_row("0", "Exit", "Close application")
    
    console.print(table)


def main():
    console.print(Panel.fit(
        "[bold blue]📚 Self-Evolving Educational Ecosystem[/bold blue]\n"
        "[green]AI-Powered Adaptive Learning That Grows[/green]\n"
        "[dim]Author: Pranay M[/dim]",
        border_style="blue"
    ))
    
    ecosystem = EvolvingEducationalEcosystem()
    
    while True:
        display_menu()
        console.print(f"[dim]Curriculum Version: {ecosystem.curriculum_version:.1f}[/dim]")
        
        choice = Prompt.ask("\n[cyan]Select option[/cyan]", default="0")
        
        if choice == "0":
            console.print("[yellow]Goodbye! Education evolves! 📚[/yellow]")
            break
        
        elif choice == "7":
            if ecosystem.evolution_history:
                for i, evo in enumerate(ecosystem.evolution_history[-3:], 1):
                    console.print(f"\n[bold]Evolution {i}:[/bold]")
                    console.print(json.dumps(evo.get('evolution_summary', {}), indent=2))
            else:
                console.print("[dim]No evolution history yet.[/dim]")
            continue
        
        with console.status("[bold green]Evolving..."):
            if choice == "1":
                console.print("[dim]Enter outcome data (end with 'EOF'):[/dim]")
                lines = []
                while True:
                    line = input()
                    if line.strip() == "EOF":
                        break
                    lines.append(line)
                result = ecosystem.analyze_learning_outcomes("\n".join(lines))
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="📊 Outcome Analysis"))
            
            elif choice == "2":
                curriculum = {"version": ecosystem.curriculum_version, "subjects": SUBJECTS}
                feedback = {"success_rate": Prompt.ask("Success rate", default="75%"),
                           "issues": Prompt.ask("Main issues", default="engagement")}
                result = ecosystem.evolve_curriculum(curriculum, feedback)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🔄 Curriculum Evolution"))
            
            elif choice == "3":
                topic = Prompt.ask("Topic")
                profile = {
                    "level": Prompt.ask("Level", default="intermediate"),
                    "style": Prompt.ask("Learning style", default="visual"),
                    "pace": Prompt.ask("Pace", default="moderate")
                }
                result = ecosystem.generate_adaptive_content(topic, profile)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="📖 Adaptive Content"))
            
            elif choice == "4":
                objectives = Prompt.ask("Learning objectives (comma-separated)").split(",")
                assess_type = Prompt.ask("Type", choices=["formative", "summative"], default="formative")
                result = ecosystem.design_adaptive_assessment(objectives, assess_type)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="📝 Adaptive Assessment"))
            
            elif choice == "5":
                knowledge = Prompt.ask("New knowledge to integrate")
                field = Prompt.ask("Field", default="Science")
                result = ecosystem.integrate_emerging_knowledge(knowledge, field)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🆕 Knowledge Integration"))
            
            elif choice == "6":
                learner = {
                    "name": Prompt.ask("Learner name", default="Student"),
                    "current_level": Prompt.ask("Current level", default="grade 8"),
                    "strengths": Prompt.ask("Strengths", default="math, logic"),
                    "challenges": Prompt.ask("Challenges", default="writing")
                }
                goals = Prompt.ask("Goals (comma-separated)").split(",")
                result = ecosystem.personalize_pathway(learner, goals)
                console.print(Panel(Markdown(f"```json\n{json.dumps(result, indent=2)}\n```"),
                                   title="🛤️ Personalized Pathway"))
        
        console.print("\n" + "="*60)


if __name__ == "__main__":
    main()
