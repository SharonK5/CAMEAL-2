# ingestion/stages/base_stage.py

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from ingestion.context.execution_context import ExecutionContext


class BaseStage(ABC):
    """
    Canonical ingestion stage.

    Every ingestion stage executes through this interface.
    
    Responsibilities:
    - Execute the stage logic
    - Track execution time
    - Record metrics
    - Handle errors consistently
    - Validate preconditions
    - Clean up resources
    """

    name: str = "unnamed"

    @abstractmethod
    def execute(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:
        """
        Execute the stage.

        This is the main method that stages must implement.
        """
        raise NotImplementedError

    def validate(
        self,
        context: ExecutionContext,
    ) -> None:
        """
        Optional preconditions.

        Override this to validate inputs before execution.
        Raises ValueError if validation fails.
        """
        pass

    def cleanup(
        self,
        context: ExecutionContext,
    ) -> None:
        """
        Optional cleanup.

        Override this to clean up resources after execution.
        """
        pass

    def process(
        self,
        context: ExecutionContext,
    ) -> ExecutionContext:
        """
        Backward compatibility wrapper.

        This wraps execute() with timing, validation, error handling,
        and cleanup. Stages should override execute() directly.

        Remove after migration.
        """
        self.validate(context)

        # Start timing
        context.start_stage_timer(self.name)

        try:
            # Execute the stage
            context = self.execute(context)
            
            # Record duration
            context.record_stage_duration(self.name)
            
            # Mark as completed
            context.mark_completed(self.name)
            
        except Exception as e:
            # Record the error
            error_msg = f"Stage '{self.name}' failed: {str(e)}"
            context.add_error(error_msg)
            
            # Record failure metric
            context.record_stage_metric(
                self.name,
                "status",
                "failed"
            )
            context.record_stage_metric(
                self.name,
                "error",
                str(e)
            )
            
            # Re-raise to stop the pipeline
            raise
        
        # Record success metric
        context.record_stage_metric(
            self.name,
            "status",
            "completed"
        )

        self.cleanup(context)

        return context
