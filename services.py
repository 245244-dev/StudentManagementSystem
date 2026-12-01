"""Business logic and independent simulated backend jobs."""
import asyncio
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from time import perf_counter, sleep

IO_DELAY_SECONDS = 2
GRADE_THRESHOLDS = ((90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F"))


def calculate_grade(mark: float) -> str:
    """Return a letter grade for a numeric mark from 0 through 100."""
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number")
    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100")
    for threshold, grade in GRADE_THRESHOLDS:
        if mark >= threshold:
            return grade
    raise ValueError("Unable to calculate grade")


class StudentService:
    """In-memory student record service used by the lab application."""

    def __init__(self):
        self._records = {}
        self._next_id = 1

    @staticmethod
    def _validate(data):
        name = data.get("name")
        mark = data.get("mark")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string")
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError("Mark must be a number")
        if not 0 <= mark <= 100:
            raise ValueError("Mark must be between 0 and 100")
        return {"name": name.strip(), "mark": mark}

    def list_students(self):
        """Return a copy of all student records."""
        return deepcopy(list(self._records.values()))

    def create_student(self, data):
        """Validate and create a student with a unique ID."""
        record = self._validate(data)
        student = {"id": self._next_id, **record}
        self._records[self._next_id] = student
        self._next_id += 1
        return deepcopy(student)

    def update_student(self, student_id, data):
        """Update an existing student; return None when it does not exist."""
        if student_id not in self._records:
            return None
        record = self._validate(data)
        self._records[student_id] = {"id": student_id, **record}
        return deepcopy(self._records[student_id])

    def delete_student(self, student_id):
        """Delete a student and report whether a record existed."""
        return self._records.pop(student_id, None) is not None


def _job_outputs(snapshot):
    """Build local outputs from a fixed input snapshot."""
    return [
        ("save_sample_student", {"saved": True, "student": snapshot}),
        ("calculate_grade", {"grade": calculate_grade(snapshot["mark"])}),
        ("prepare_report", {"report": f'Report prepared for {snapshot["name"]}'}),
        ("send_notification", {"notification": f'Notification prepared for {snapshot["name"]}'}),
    ]


def _blocking_job(job):
    sleep(IO_DELAY_SECONDS)
    return {"job": job[0], "result": job[1]}


async def _async_job(job):
    await asyncio.sleep(IO_DELAY_SECONDS)
    return {"job": job[0], "result": job[1]}


def process_jobs(mode):
    """Run four independent jobs sequentially, in threads, or with asyncio."""
    snapshot = {"id": 100, "name": "Sample Student", "mark": 85}
    jobs = _job_outputs(snapshot)
    started = perf_counter()

    if mode == "sequential":
        results = [_blocking_job(job) for job in jobs]
    elif mode == "threaded":
        with ThreadPoolExecutor(max_workers=4) as executor:
            results = list(executor.map(_blocking_job, jobs))
    elif mode == "asyncio":
        async def run_all():
            return await asyncio.gather(*(_async_job(job) for job in jobs))
        results = asyncio.run(run_all())
    else:
        raise ValueError("Unsupported mode")

    elapsed = round(perf_counter() - started, 3)
    return {"mode": mode, "elapsed_seconds": elapsed, "jobs": results}
