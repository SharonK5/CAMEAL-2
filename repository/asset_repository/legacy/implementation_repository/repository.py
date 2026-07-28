# repository/decision_memory/implementation_repository/repository.py
import uuid
import logging
from typing import Dict, Any, List, Optional

from ...foundation.base import Repository
from ...foundation.exceptions import EntityNotFoundError, DuplicateEntityError
from ...foundation.events import RepositoryEvent

from .models import Program, Project, Activity, Milestone, ResponsibleActor, StatusUpdate
from .validators import ImplementationValidator

from kernel.events import EventBus
from kernel.lifecycle import HealthStatus

logger = logging.getLogger(__name__)


class ImplementationRepository(Repository):
    """Repository for implementation tracking (programs, projects, activities, milestones)."""

    def __init__(self, event_bus: Optional[EventBus] = None, sector=None):
        super().__init__(event_bus=event_bus, sector=sector)
        self._programs: Dict[str, Program] = {}
        self._projects: Dict[str, Project] = {}
        self._activities: Dict[str, Activity] = {}
        self._milestones: Dict[str, Milestone] = {}
        self._actors: Dict[str, ResponsibleActor] = {}
        self._validator = ImplementationValidator()

    def start(self) -> None:
        self._initialized = True
        self._running = True
        logger.info("ImplementationRepository started")

    def stop(self) -> None:
        self._initialized = False
        self._running = False
        logger.info("ImplementationRepository stopped")

    def health(self) -> HealthStatus:
        return HealthStatus.HEALTHY if self._initialized else HealthStatus.UNHEALTHY

    # ---------- Actors ----------
    def store_actor(self, actor: ResponsibleActor) -> str:
        if not actor.id:
            actor.id = str(uuid.uuid4())
        if actor.id in self._actors:
            raise DuplicateEntityError(f"Actor '{actor.id}' already exists")
        self._actors[actor.id] = actor
        return actor.id

    def get_actor(self, actor_id: str) -> Optional[ResponsibleActor]:
        return self._actors.get(actor_id)

    # ---------- Programs ----------
    def store_program(self, program: Program) -> str:
        self._validator.validate_program(program)
        if not program.id:
            program.id = str(uuid.uuid4())
        if program.id in self._programs:
            raise DuplicateEntityError(f"Program '{program.id}' already exists")
        self._programs[program.id] = program
        self.publish_event(RepositoryEvent(
            repository_name="implementation",
            entity_id=program.id,
            event_type="created",
            payload={"name": program.name, "domain": program.domain},
        ))
        return program.id

    def get_program(self, program_id: str) -> Optional[Program]:
        return self._programs.get(program_id)

    def update_program_status(self, program_id: str, status: str) -> bool:
        program = self._programs.get(program_id)
        if not program:
            raise EntityNotFoundError(f"Program '{program_id}' not found")
        program.status = status
        program.touch()
        return True

    def search_programs(self, domain: Optional[str] = None, status: Optional[str] = None) -> List[Program]:
        results = []
        for program in self._programs.values():
            if domain and program.domain != domain:
                continue
            if status and program.status != status:
                continue
            results.append(program)
        return results

    # ---------- Projects ----------
    def add_project_to_program(self, program_id: str, project: Project) -> str:
        program = self._programs.get(program_id)
        if not program:
            raise EntityNotFoundError(f"Program '{program_id}' not found")
        if not project.id:
            project.id = str(uuid.uuid4())
        # Check duplicate in program
        for p in program.projects:
            if p.id == project.id:
                raise DuplicateEntityError(f"Project '{project.id}' already exists in program '{program_id}'")
        program.projects.append(project)
        program.touch()
        return project.id

    def get_project(self, project_id: str) -> Optional[Project]:
        for program in self._programs.values():
            for project in program.projects:
                if project.id == project_id:
                    return project
        return None

    def update_project_status(self, project_id: str, status: str) -> bool:
        project = self.get_project(project_id)
        if not project:
            raise EntityNotFoundError(f"Project '{project_id}' not found")
        project.status = status
        project.touch()
        return True

    # ---------- Activities ----------
    def add_activity_to_project(self, project_id: str, activity: Activity) -> str:
        project = self.get_project(project_id)
        if not project:
            raise EntityNotFoundError(f"Project '{project_id}' not found")
        if not activity.id:
            activity.id = str(uuid.uuid4())
        for a in project.activities:
            if a.id == activity.id:
                raise DuplicateEntityError(f"Activity '{activity.id}' already exists")
        project.activities.append(activity)
        project.touch()
        return activity.id

    def get_activity(self, activity_id: str) -> Optional[Activity]:
        for program in self._programs.values():
            for project in program.projects:
                for activity in project.activities:
                    if activity.id == activity_id:
                        return activity
        return None

    def update_activity_status(self, activity_id: str, status: str) -> bool:
        activity = self.get_activity(activity_id)
        if not activity:
            raise EntityNotFoundError(f"Activity '{activity_id}' not found")
        activity.status = status
        activity.touch()
        return True

    # ---------- Milestones ----------
    def add_milestone_to_activity(self, activity_id: str, milestone: Milestone) -> str:
        activity = self.get_activity(activity_id)
        if not activity:
            raise EntityNotFoundError(f"Activity '{activity_id}' not found")
        if not milestone.id:
            milestone.id = str(uuid.uuid4())
        for m in activity.milestones:
            if m.id == milestone.id:
                raise DuplicateEntityError(f"Milestone '{milestone.id}' already exists")
        activity.milestones.append(milestone)
        activity.touch()
        return milestone.id

    def complete_milestone(self, milestone_id: str, completed_date: str) -> bool:
        # Search all activities for the milestone
        for program in self._programs.values():
            for project in program.projects:
                for activity in project.activities:
                    for milestone in activity.milestones:
                        if milestone.id == milestone_id:
                            milestone.status = "completed"
                            milestone.completed_date = completed_date
                            milestone.touch()
                            return True
        raise EntityNotFoundError(f"Milestone '{milestone_id}' not found")

    # ---------- Base Repository ----------
    def get(self, entity_id: str) -> Optional[Dict[str, Any]]:
        if entity_id in self._programs:
            return self._programs[entity_id].to_dict()
        # Projects, activities, milestones are nested; we don't expose them directly via get by ID
        # but we could implement a separate lookup.
        return None

    def store(self, obj: Dict[str, Any]) -> str:
        obj_type = obj.get("type")
        if obj_type == "program":
            return self.store_program(Program(**obj))
        else:
            raise ValueError(f"Unknown implementation type: {obj_type}")

    def update(self, entity_id: str, changes: Dict[str, Any]) -> str:
        if entity_id in self._programs:
            program = self._programs[entity_id]
            for key, value in changes.items():
                if hasattr(program, key):
                    setattr(program, key, value)
            program.touch()
            return entity_id
        else:
            raise EntityNotFoundError(f"Entity '{entity_id}' not found")

    def search(self, query: Dict[str, Any]) -> List[Dict[str, Any]]:
        domain = query.get("domain")
        status = query.get("status")
        results = self.search_programs(domain, status)
        return [r.to_dict() for r in results]

    def delete(self, entity_id: str) -> bool:
        if entity_id in self._programs:
            del self._programs[entity_id]
            return True
        return False
