# Sample Run 3: Failure Recovery

## User Goal

Research AI in healthcare.

## Initial Tool Failure

**Tool:** Web Search

**First attempt:** Failed

**Error:** Simulated search timeout.

## Recovery Process

1. The executor detected the timeout exception.
2. The executor retried the Web Search tool.
3. The second attempt returned three simulated sources.
4. The previous error was cleared from the execution log.
5. The results were passed to the validator.

## Tool Execution

**Attempts used:** 2

**Sources collected:** 3

**Tool success:** True

## Validation

- Goal present: True
- Results present: True
- Sources present: True
- Execution successful: True

**Validation message:** Validation passed.

## Final Decision

```text
research_successful
```

**Reason:** Sufficient sources were collected and validated.

## Conclusion

The agent successfully recovered from a deliberately induced Web Search timeout by retrying the tool and completing the research task.