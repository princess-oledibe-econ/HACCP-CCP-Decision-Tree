"""
Title: Codex Alimentarius Critical Control Point (CCP) Classifier
Author: Princess Diana Oledibe
Description: Translates international food safety guidelines into structured programmatic rules.
"""

class CCPDecisionTree:
    def __init__(self, step_name, hazard_desc):
        self.step_name = step_name
        self.hazard_desc = hazard_desc

    def classify_step(self, q1_control_exists, q1a_modification_needed, q2_eliminates_hazard, q3_could_increase, q4_subsequent_step_eliminates):
        print(f"\nEvaluating Step: {self.step_name} | Hazard: {self.hazard_desc}")
        
        # Q1: Do control measures exist at this step or subsequent steps?
        if not q1_control_exists:
            if q1a_modification_needed:
                return "Modify step, process, or product (Control necessary for safety)."
            else:
                return "Not a CCP (Prerequisite control standard applies)."
        
        # Q2: Is this step specifically designed to eliminate or reduce the hazard to an acceptable level?
        if q2_eliminates_hazard:
            return "CRITICAL CONTROL POINT (CCP)"
        
        # Q3: Could contamination occur or increase to unacceptable levels?
        if q3_could_increase:
            # Q4: Will a subsequent step eliminate or reduce the hazard?
            if q4_subsequent_step_eliminates:
                return "Not a CCP (Hazard controlled by subsequent processing steps)."
            else:
                return "CRITICAL CONTROL POINT (CCP)"
        else:
            return "Not a CCP"

# Evaluate experimental pipeline steps
tomato_pasteurization = CCPDecisionTree("Sieving & Pasteurization", "Microbiological Contamination (Salmonella/Campylobacter)")
peanut_sorting = CCPDecisionTree("Visual Sort / Moisture Check", "Chemical Hazard (Aflatoxin Contamination)")

# Classify pasteurization (Q1: Yes, Q2: Yes)
result_1 = tomato_pasteurization.classify_step(
    q1_control_exists=True,
    q1a_modification_needed=False,
    q2_eliminates_hazard=True,
    q3_could_increase=True,
    q4_subsequent_step_eliminates=False
)

# Classify sorting (Q1: Yes, Q2: No, Q3: Yes, Q4: Yes (subsequent extraction removes toxin))
result_2 = peanut_sorting.classify_step(
    q1_control_exists=True,
    q1a_modification_needed=False,
    q2_eliminates_hazard=False,
    q3_could_increase=True,
    q4_subsequent_step_eliminates=True
)

print(f"Pasteurization Decision: {result_1}")
print(f"Peanut Sorting Decision: {result_2}")
