from datetime import datetime

class AppointmentPriorityQueue:
    def __init__(self):
        # stores appointments in the heap
        self.heap = []
        self.counter = 0

    def get_priority(self, appointment):
        # get the appointment score and date
        score = appointment["score"]
        slot = appointment["slot"]
        appointment_date = datetime.strptime(
            f'{slot["appointment_date"]} {slot["start_time"]}',
            "%Y-%m-%d %H:%M"
        )
        # higher scores and earlier dates get priority
        return (-score, appointment_date, self.counter)

    def insert(self, appointment):
        # add a new appointment to the heap
        priority = self.get_priority(appointment)
        self.counter += 1
        self.heap.append((priority, appointment))
        # move the appointment up to its correct position
        self._move_up(len(self.heap) - 1)

    def remove(self):
        # remove and return the highest-priority appointment
        if not self.heap:
            raise IndexError("priority queue is empty")
        highest = self.heap[0][1]
        # move the last item to the root
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self._move_down(0)
        return highest

    def peek(self):
        # view the highest-priority appointment without removing it
        if not self.heap:
            raise IndexError("priority queue is empty")
        return self.heap[0][1]

    def is_empty(self):
        # check if the heap has no appointments
        return len(self.heap) == 0

    def size(self):
        # return the number of appointments in the heap
        return len(self.heap)

    def _move_up(self, index):
        # compare an appointment with its parent
        while index > 0:
            parent = (index - 1) // 2
            # stop if the parent already has higher priority
            if self.heap[parent][0] <= self.heap[index][0]:
                break
            # swap the appointment with its parent
            self.heap[parent], self.heap[index] = (
                self.heap[index], self.heap[parent]
            )
            index = parent

    def _move_down(self, index):
        # compare an appointment with its children
        size = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index
            # find the child with the highest priority
            if left < size and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left
            if right < size and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right
            # stop if the current position is correct
            if smallest == index:
                break
            # swap with the child that has higher priority
            self.heap[index], self.heap[smallest] = (
                self.heap[smallest], self.heap[index]
            )
            index = smallest

# small example to demonstrate the priority queue
if __name__ == "__main__":
    queue = AppointmentPriorityQueue()
    # sample appointments with different scores
    appointments = [
        {
            "score": 75,
            "slot": {
                "appointment_date": "2026-12-10",
                "start_time": "10:00"
            }
        },
        {
            "score": 90,
            "slot": {
                "appointment_date": "2026-12-11",
                "start_time": "09:00"
            }
        },
        {
            "score": 85,
            "slot": {
                "appointment_date": "2026-12-09",
                "start_time": "11:00"
            }
        },
        {
            "score": 90,
            "slot": {
                "appointment_date": "2026-12-09",
                "start_time": "14:00"
            }
        }
    ]
    # insert all appointments into the heap
    for appointment in appointments:
        queue.insert(appointment)
    print("Appointments in priority order:")
    # remove appointments from highest to lowest priority
    while not queue.is_empty():
        appointment = queue.remove()
        slot = appointment["slot"]
        print(
            f"Score: {appointment['score']} | "
            f"Date: {slot['appointment_date']} | "
            f"Time: {slot['start_time']}"
        )