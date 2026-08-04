# repository/decision_memory/implementation_repository/models.py
from dataclasses import dataclass, field
from typing import Optional, Dict, Any, List

from ...foundation.models import BaseEntity


@dataclass
class ResponsibleActor(BaseEntity):
    """An entity responsible for implementation."""
    name: str
    role: str
    contact: Optional[str] = None


@dataclass
class StatusUpdate(BaseEntity):
    """A status update for an activity or milestone."""
    status: str  # e.g., "not_started", "in_progress", "completed", "delayed", "cancelled"
    progress: float  # 0.0 – 1.0
    comments: Optional[str] = None
    updated_by: Optional[str] = None


@dataclass
class Milestone(BaseEntity):
    """A milestone in a project or program."""
    name: str
    description: str
    due_date: Optional[str] = None
    completed_date: Optional[str] = None
    status: str = "pending"  # pending, completed, delayed, cancelled
    updates: List[StatusUpdate] = field(default_factory=list)


@dataclass
class Activity(BaseEntity):
    """An activity within a project or program."""
    name: str
    description: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status: str = "planned"  # planned, in_progress, completed, delayed, cancelled
    responsible_actor_id: Optional[str] = None
    milestones: List[Milestone] = field(default_factory=list)
    updates: List[StatusUpdate] = field(default_factory=list)


@dataclass
class Project(BaseEntity):
    """A project within a program."""
    name: str
    description: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status: str = "planned"
    activities: List[Activity] = field(default_factory=list)
    budget: Optional[float] = None
    budget_currency: Optional[str] = None


@dataclass
class Program(BaseEntity):
    """A program comprising multiple projects."""
    name: str
    description: str
    domain: str
    jurisdiction: Optional[str] = None
    location: Optional[str] = None
    strategy_id: Optional[str] = None
    decision_id: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status: str = "planned"
    projects: List[Project] = field(default_factory=list)
    budget: Optional[float] = None
    budget_currency: Optional[str] = None
