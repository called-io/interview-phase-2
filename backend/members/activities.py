from ninja import Router

from members.models import Activity
from members.schemas import ActivitySchema


router = Router(tags=["activities"])


@router.get("", response=list[ActivitySchema])
def list_activities(request):
    # TODO(candidate): return all activities, ordered by start time.
    # Hint: the Activity model already sorts by `starts_at` (see members/models.py).
    return []