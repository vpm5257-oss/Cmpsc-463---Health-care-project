
# tests all four algorithms together using the healthcare database

from main import find_best_appointments
from priority_queue import AppointmentPriorityQueue


def test_all_algorithms():

    print("\n===== INTEGRATION TEST =====")

    # run linear search, filtering and merge sort
    ranked_appointments = find_best_appointments(
        specialty="Cardiology",
        preferred_time="09:00"
    )

    # make sure appointments were found
    if not ranked_appointments:
        print("No suitable appointments found.")
        return

    # add the ranked appointments to the priority queue
    queue = AppointmentPriorityQueue()

    for appointment in ranked_appointments:
        queue.insert(appointment)

    print("\nStep 4 - Binary Heap Priority Queue:")
    print(f"Added {queue.size()} appointments to the heap.")

    # remove appointments from highest to lowest priority
    heap_results = []

    while not queue.is_empty():
        heap_results.append(queue.remove())

    # compare the heap order with the merge sort order
    if heap_results == ranked_appointments:
        print("PASS: Priority queue matches Merge Sort order.")
    else:
        print("FAIL: Priority queue order does not match Merge Sort.")

    # display the final appointment recommendations
    print("\nFinal appointment recommendations:")

    for appointment in heap_results:
        slot = appointment["slot"]
        doctor = appointment["doctor"]

        print(
            f'Score: {appointment["score"]} | '
            f'Doctor: {doctor["name"]} | '
            f'Date: {slot["appointment_date"]} | '
            f'Time: {slot["start_time"]}'
        )

    print("\n===== TEST FINISHED =====")


if __name__ == "__main__":
    test_all_algorithms()
