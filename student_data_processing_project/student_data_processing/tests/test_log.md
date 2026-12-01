# Test Log

Date executed: 2026-11-26

| Test ID | Module | Input / condition | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC-01 | Loading | Valid CSV | DataFrame loaded and shape displayed | To be verified on your computer | Pending |
| TC-02 | Loading | Wrong path | Clear error; no crash | To be verified on your computer | Pending |
| TC-03 | Loading | Empty CSV | File is empty message | To be verified on your computer | Pending |
| TC-04 | Cleaning | Exact duplicate rows | Duplicate rows removed | To be verified on your computer | Pending |
| TC-05 | Cleaning | Missing numeric value; median strategy | Missing value filled with median | To be verified on your computer | Pending |
| TC-06 | Cleaning | Mark = 105 | Flagged invalid and treated as missing | To be verified on your computer | Pending |
| TC-07 | Collections | Repeated department values | Set contains unique departments | To be verified on your computer | Pending |
| TC-08 | Collections | Department frequency | Dictionary counts match records | To be verified on your computer | Pending |
| TC-09 | Filtering | maths > 80 | Only matching records returned | To be verified on your computer | Pending |
| TC-10 | Filtering | No matching condition | No matching records message | To be verified on your computer | Pending |
| TC-11 | Sorting | Total descending | Highest total appears first | To be verified on your computer | Pending |
| TC-12 | Sorting | Department then total descending | Correct within-department order | To be verified on your computer | Pending |
| TC-13 | Grouping | Group by department | Group counts sum to student count | To be verified on your computer | Pending |
| TC-14 | Frequency | Relative frequency | Percentages sum to 100% | To be verified on your computer | Pending |
| TC-15 | NumPy | [[80,70,60],[90,85,75]] | Row sums 210,250; column means 85,77.5,67.5 | To be verified on your computer | Pending |
| TC-16 | NumPy | Boolean mask marks < 35 | Only failing scores returned | To be verified on your computer | Pending |
| TC-17 | NumPy | np.clip(marks + 5,0,100) | No value exceeds 100 | To be verified on your computer | Pending |
| TC-18 | Pandas | Grade boundary checks | 90=A+, 35=E, 34=F | To be verified on your computer | Pending |
| TC-19 | Reporting | Empty DataFrame | No data available message | To be verified on your computer | Pending |
| TC-20 | Reporting | Full pipeline | All three reports generated | To be verified on your computer | Pending |
