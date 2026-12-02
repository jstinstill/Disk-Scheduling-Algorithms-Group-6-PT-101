# Disk Scheduling Simulator User Guide

## 1. Introduction

The **Disk Scheduling Simulator** is a Python-based program designed to demonstrate and compare three disk scheduling algorithms used in operating systems:

- **First Come First Served (FCFS)**
- **Shortest Seek Time First (SSTF)**
- **SCAN (Elevator Algorithm)**

The program simulates how a disk's read/write head moves between different cylinder positions to process incoming requests. It calculates the total head movement for each algorithm and provides a comparison to determine which algorithm requires the least movement.

This program is intended for educational purposes, particularly for understanding disk scheduling concepts and how different algorithms affect disk head movement.

## 2. System Requirements

Before running the program, ensure that the following requirements are met:

| Requirement | Description |
|---|---|
| Programming Language | Python 3.x |
| Software | Any Python-compatible IDE or code editor (e.g., IDLE, Visual Studio Code, PyCharm) |
| Hardware | A computer capable of running Python |
| Input | Keyboard for entering disk configuration and scheduling information |
| Additional Libraries | None required |

No additional Python libraries or external installations are required.

## 3. Getting Started

### 3.1 Running the Program

1. Open the Python file containing the Disk Scheduling Simulator.
2. Run the program using your preferred Python IDE or terminal.
3. Wait for the welcome screen and main menu to appear.
4. Select the desired algorithm or comparison option by entering its corresponding menu number.

### 3.2 Main Menu

The program displays five options:

| Option | Function | Description |
|---|---|---|
| 1 | FCFS | Simulates First Come First Served scheduling. |
| 2 | SSTF | Simulates Shortest Seek Time First scheduling. |
| 3 | SCAN | Simulates the SCAN (Elevator) algorithm. |
| 4 | Compare Algorithms | Runs all three algorithms and compares their total head movements. |
| 5 | Exit | Terminates the program. |

Enter a number from **1 to 5** to select an option.

### 3.3 Required Inputs

After choosing an option, enter the following whole-number values in order:

| Input | Description | Validation Rule |
|---|---|---|
| Minimum Disk Cylinder | The lowest cylinder number on the disk. | Must be 0 or greater. |
| Maximum Disk Cylinder | The highest cylinder number on the disk. | Must be strictly greater than the minimum cylinder. |
| Initial Head Position | The starting cylinder of the read/write head. | Must be within the minimum and maximum disk range. |
| Number of Requests | The number of I/O cylinder requests in the queue. | Must be at least 1. |
| Request Queue | The requested cylinder positions, entered one at a time. | Each request must be within the disk range. |
| Initial SCAN Direction | Determines whether the head moves up or down first. | Only required for options 3 and 4. Must be either `up` or `down`. |

### 3.4 Input Validation Rules

The program implements input validation to prevent invalid entries and unexpected errors.

- Only whole-number digits are accepted for cylinder values and menu choices.
- Decimals, letters, symbols, and blank entries trigger an error prompt.
- Negative cylinder numbers are rejected.
- Out-of-range numbers are rejected automatically.
- The maximum cylinder must be greater than the minimum cylinder.
- The initial head position and all requests must fall within the specified disk range.
- At least one disk request must be provided.
- SCAN direction accepts only `up` or `down`.

Invalid inputs prompt the user to enter a valid value again without crashing the program.

## 4. Understanding the Algorithms

### 4.1 FCFS (First Come, First Served)

Services disk requests in the exact order they were entered into the queue, regardless of the distance between cylinder positions.

### 4.2 SSTF (Shortest Seek Time First)

Always selects the pending request closest to the current head position to minimize the immediate seek distance.

### 4.3 SCAN (Elevator Algorithm)

Moves the disk head in one direction (up or down), servicing all requests along the way until reaching the disk boundary (maximum or minimum cylinder). It then reverses direction to service the remaining requests.

## 5. Interpreting the Output

### 5.1 Single Algorithm Output (Options 1–3)

When running an individual algorithm, the system displays the following information:

| Output | Description |
|---|---|
| Algorithm Description | A brief summary of how the selected algorithm operates. |
| Initial Head & Requests Queue | Confirms the starting cylinder and input sequence. |
| Service Sequence | Shows the exact path of cylinders visited from start to finish. |
| Step-by-Step Movement Table | Lists each step, starting cylinder, destination cylinder, and calculated movement using `|To - From|`. |
| Total Head Movement | The sum of all step movements, measured in cylinders. |

**Note:** Any boundary cylinder visited during a SCAN reversal is labeled `(disk boundary)`.

### 5.2 Algorithm Comparison Output (Option 4)

When comparing all three algorithms, the system displays:

**Comparison Table**

Lists FCFS, SSTF, and SCAN alongside their total head movements and differences relative to the best-performing algorithm.

**Summary Block**

Highlights the following:

- Best Algorithm
- Least Movement
- Most Movement
- Overall Difference between the most and least efficient algorithms

## 6. Test Cases

The following test cases were performed to verify the functionality, accuracy, and input validation of the Disk Scheduling Simulator.

### 6.1 Algorithm Functionality Tests

These test cases verify whether each scheduling algorithm produces the expected service sequence and total head movement.

| Test Case ID | Test Objective | Input Data | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC_01 | Verify FCFS serves requests in the order entered. | Choice: 1; Min: 0; Max: 199; Head: 53; Requests: 98, 183, 37, 122, 14, 124, 65, 67 | `53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67` Total: **640 cylinders** | Same sequence; Total Head Movement: 640 cylinders. | PASS |
| TC_02 | Verify SSTF always picks the closest request. | Choice: 2; Min: 0; Max: 199; Head: 53; Requests: Shared data from TC_01. | `53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183` Total: **236 cylinders** | Same sequence; Total Head Movement: 236 cylinders. | PASS |
| TC_03 | Verify SCAN going up reaches the maximum boundary before reversing. | Choice: 3; Min: 0; Max: 199; Head: 53; Requests: Shared data from TC_01; Direction: `up` | `53 → 65 → 67 → 98 → 122 → 124 → 183 → 199 → 37 → 14` Total: **331 cylinders**. Cylinder 199 labeled as disk boundary. | Same sequence; 199 labeled `(disk boundary)`; Total: 331 cylinders. | PASS |
| TC_04 | Verify SCAN going down reaches the minimum boundary before reversing. | Choice: 3; Min: 0; Max: 199; Head: 53; Requests: Shared data from TC_01; Direction: `down` | `53 → 37 → 14 → 0 → 65 → 67 → 98 → 122 → 124 → 183` Total: **236 cylinders**. Cylinder 0 labeled as disk boundary. | Same sequence; 0 labeled `(disk boundary)`; Total: 236 cylinders. | PASS |
| TC_05 | Verify the comparison of all algorithms. | Choice: 4; Min: 0; Max: 199; Head: 53; Requests: Shared data from TC_01; Direction: `up` | FCFS: 640 (+404); SSTF: 236 (BEST); SCAN: 331 (+95). Best: SSTF. | Table matches expected results. Best Algorithm: SSTF; Least: 236; Most: 640; Difference: 404. | PASS |
| TC_06 | Verify SCAN when all requests are on one side of the head. | Choice: 3; Min: 0; Max: 199; Head: 10; Requests: 20, 30; Direction: `up` | `10 → 20 → 30`. No boundary visit required. Total: **20 cylinders**. | Same sequence; Total: 20 cylinders. | PASS |

### 6.2 Input Validation Tests

These test cases verify whether the program correctly handles invalid inputs and prevents unexpected termination.

| Test Case ID | Test Objective | Input Data | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC_07 | Verify an out-of-range menu choice is rejected. | Choice: `9` | Displays an error stating that the user must choose a number from 1 to 5, then prompts again. | `ERROR: 9 is invalid. That is not on the menu. Choose a number from 1 to 5.` | PASS |
| TC_08 | Verify a non-numeric input is handled. | Minimum Cylinder: `abc` | Displays an error stating that the input is not a whole number, then prompts again without crashing. | `ERROR: 'abc' is not a whole number.` Program re-prompts. | PASS |
| TC_09 | Verify a negative minimum cylinder is rejected. | Minimum Cylinder: `-5` | Displays an error stating that cylinder numbers cannot be negative. | `ERROR: -5 is invalid. Cylinder numbers cannot be negative. Enter 0 or higher.` | PASS |
| TC_10 | Verify an invalid range (maximum less than minimum) is handled. | Minimum: `100`; Maximum: `50` | Displays an error stating that the maximum must be greater than the minimum, then prompts again. | `ERROR: 50 is invalid. The maximum must be greater than the minimum (100), so the disk range is invalid.` | PASS |
| TC_11 | Verify a maximum equal to the minimum is rejected. | Minimum: `50`; Maximum: `50` | Displays the same invalid-range error and prompts again. | `ERROR: 50 is invalid. The maximum must be greater than the minimum (50).` | PASS |
| TC_12 | Verify a head position outside the disk range is rejected. | Minimum: 0; Maximum: 199; Head: `250` | Displays an error stating that the head must be inside the disk range of 0 to 199. | `ERROR: 250 is invalid. The head must be inside the disk range (0 to 199).` | PASS |
| TC_13 | Verify a decimal number of requests is rejected. | Number of Requests: `3.5` | Displays an error stating that the input is not a whole number, then prompts again. | `ERROR: '3.5' is not a whole number.` Program re-prompts. | PASS |
| TC_14 | Verify zero and blank entries for the number of requests are rejected. | Number of Requests: `0`, then blank input. | Zero triggers an error stating that at least one request is required. Blank input triggers a whole-number error. | `ERROR: 0 is invalid. There must be at least 1 request to schedule.` Then `ERROR: '' is not a whole number.` | PASS |
| TC_15 | Verify a request outside the disk range is rejected. | Minimum: 0; Maximum: 199; Request: `300` | Displays an error stating that the request must be inside the disk range, then prompts again. | `ERROR: 300 is invalid. A request must be inside the disk range (0 to 199).` | PASS |
| TC_16 | Verify an invalid SCAN direction is rejected. | Direction: `left` | Displays an error stating that only `up` or `down` is accepted, then prompts again. | `ERROR: 'left' is not valid. Only the words 'up' or 'down' are accepted.` | PASS |

### 6.3 Program Termination Test

This test case verifies whether the program terminates correctly when the user selects the exit option.

| Test Case ID | Test Objective | Input Data | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC_17 | Verify the program exits correctly. | Choice: `5` | Displays `Goodbye!` and terminates the program. | `Goodbye!` displayed and the program ended. | PASS |
