"""Define workspace and membership API models."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class WorkspaceRole(str, Enum):
    """Describe a workspace member's authorization level."""

    OWNER = "owner"
    MEMBER = "member"


class WorkspaceCreate(BaseModel):
    """Accept validated data for a new workspace.

    Attributes:
        name: Human-readable workspace name.
    """

    name: str = Field(min_length=1, max_length=120)

    @field_validator("name")
    @classmethod
    def normalize_name(cls, value: str) -> str:
        """Strip a workspace name and reject whitespace-only values.

        Args:
            value: User-supplied workspace name.

        Returns:
            The normalized workspace name.

        Raises:
            ValueError: If the normalized name is empty.
        """
        normalized = value.strip()
        if not normalized:
            raise ValueError("Workspace name cannot be blank")
        return normalized


class Workspace(BaseModel):
    """Expose a workspace visible to the requesting member.

    Attributes:
        id: Stable workspace identifier.
        name: Human-readable workspace name.
        owner_id: Identity of the creator and owner.
        created_at: UTC creation timestamp.
    """

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    owner_id: str
    created_at: datetime


class WorkspaceMember(BaseModel):
    """Expose one member's role in a workspace.

    Attributes:
        user_id: Member identity.
        role: Member's workspace role.
    """

    user_id: str = Field(min_length=1, max_length=200)
    role: WorkspaceRole


class MemberUpsert(BaseModel):
    """Accept data for inviting or changing a member.

    Attributes:
        user_id: Identity to add or update.
        role: Role to grant. Owners cannot be assigned through this endpoint.
    """

    user_id: str = Field(min_length=1, max_length=200)
    role: WorkspaceRole = WorkspaceRole.MEMBER


class MemberRoleUpdate(BaseModel):
    """Accept a role change for an existing member.

    Attributes:
        role: Replacement role. Owners cannot be assigned through this endpoint.
    """

    role: WorkspaceRole
