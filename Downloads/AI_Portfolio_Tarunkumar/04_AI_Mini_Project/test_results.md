# Test Results – Marketing Campaign Performance Reporter

## 1. Testing Overview

The Marketing Campaign Performance Reporter was tested to verify the correctness of its KPI calculations and handling of zero values.

## 2. Test Cases

| Test ID | Test Description | Expected Result |
|---|---|---|
| TC01 | Required column validation | All required columns identified |
| TC02 | Safe division | Correct division result |
| TC03 | Zero denominator | N/A returned |
| TC04 | CTR calculation | Correct CTR calculated |
| TC05 | Conversion rate | Correct conversion rate calculated |
| TC06 | CPC calculation | Correct cost per click calculated |
| TC07 | CPA calculation | Correct cost per acquisition calculated |
| TC08 | Zero clicks | N/A returned for affected KPIs |
| TC09 | Zero conversions | N/A returned for CPA |

## 3. Test Execution

Run the following command:

```bash
python -m unittest test_app -v
```

## 4. Actual Test Results

Update this section after running the tests.

- Total test cases: 9
- Passed: [Enter actual count]
- Failed: [Enter actual count]
- Status: [Enter actual result]

## 5. Testing Conclusion

The unit tests check the core KPI calculation functions, including handling of zero denominators.

Additional manual testing is required for CSV uploads, invalid data, Streamlit dashboard functionality, and Groq API report generation.

Only verified test results should be reported as successful.