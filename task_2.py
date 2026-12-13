# Logical Evaluation and Conditional Branching
exam_score = 82
attendance_ratio = 0.88

# Compound boolean expression with indentation hierarchy
if exam_score >= 90 and attendance_ratio >= 0.85:
    status = "Honors Exemption"
elif exam_score >= 70 and attendance_ratio >= 0.75:
    status = "Regular Pass"
elif exam_score < 70 and attendance_ratio >= 0.75:
    status = "Academic Remediation Required"
else:
    # Captures failing grades or deficient attendance
    status = "Disqualified / Mandatory Retake"

print(f"Evaluation Decision: {status}")
