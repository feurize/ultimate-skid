# Evidence and acceptance

Record the source and host versions and the scope before comparing. A source that cannot run supports inference from source code. A description supports an acceptance specification and explicit assumptions.

| Level | Evidence |
| --- | --- |
| Byte identity | Same bytes or a matching digest for the files or stable outputs |
| Contract parity | Same externally visible results, settings, order, errors, side effects, and cleanup for the cases exercised |
| Measured timing or rendering | Same checkpoints within a stated tolerance on a named runtime, device, or viewport |
| Visual or auditory comparison | Representative frames or playback observations with the comparison conditions and visible or audible differences |

Pick a level per requirement. Use exact comparisons for stable behavior. Document variables, such as absolute paths or generated IDs, before normalization. Compare behavior through the ordinary command, route, event, render, or playback path.

For medium and large work, use a matrix with requirement ID, source evidence, target owner, check, and result. Mark each as matched, intentionally adapted, failing, or untested. Record the required evidence or missing input for any blocker.

Use a normal case, a meaningful boundary, an error or cancellation case, and a preservation check for the existing host path when relevant. Keep timing baselines and rendered comparisons representative. A successful build verifies integration only where the build exercises it.
