class MEALEngine:
    """
    Handles Monitoring, Evaluation, Accountability, and Learning.
    """
    def __init__(self):
        self.name = "MEAL Engine"

    def execute(self, payload: dict):
        # Extract the intent deeper
        query = payload.get('query', '')
        context = payload.get('context', {})
        
        # Determine which MEAL function to run (Simple routing based on query keywords)
        if "monitor" in query.lower() or "indicator" in query.lower():
            return self.monitor(context, query)
        elif "evaluate" in query.lower():
            return self.evaluate(context, query)
        elif "accountability" in query.lower() or "who" in query.lower():
            return self.accountability(context, query)
        else:
            # Default to Learning
            return self.learn(context, query)

    def monitor(self, context: dict, query: str):
        # Simulate fetching threshold from knowledge/parameters/ (we'll hardcode for demo)
        thresholds = {"rainfall": 50, "temperature": 30}
        current_values = {"rainfall": 45, "temperature": 32}  # Simulated evidence
        
        alerts = []
        for key, val in current_values.items():
            if key in thresholds and val > thresholds[key]:
                alerts.append(f"{key} is {val} (threshold: {thresholds[key]})")
        
        return {
            "function": "Monitoring",
            "location": context.get("spatial"),
            "alerts": alerts if alerts else "All indicators normal."
        }

    def evaluate(self, context: dict, query: str):
        return {"function": "Evaluation", "status": "Impact assessment complete.", "location": context.get("spatial")}
    
    def accountability(self, context: dict, query: str):
        return {"function": "Accountability", "status": "Responsibility traced.", "location": context.get("spatial")}

    def learn(self, context: dict, query: str):
        return {"function": "Learning", "status": "Lesson captured for future adaptation.", "location": context.get("spatial")}
