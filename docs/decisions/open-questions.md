# Open questions

Cameron decides these. Each one has a recommendation and a point in the plan where the work needs an answer.

## During phase 0

**Does the ONNX model sound as good as the version we tested?** Compare them on the same songs before the cleanup test.
The ONNX version works in 4-second pieces, and its page says that shorter pieces lower the quality.

## Before phase 1

**Which layers matter most?** We recommend guitar and lead sounds first, and synths second.

**How do we split the drums without Python?** We recommend trying to convert the drum model. If that fails, leave the
drums as one layer in the first release.

**Which C++ version and code style do we use?** We recommend C++20 and the JUCE style, because our code sits next to
JUCE code. The [code standards step](../plan/phase-1-engine/02-set-the-code-standards.md) needs the answer.

## Before phase 2

**Which layout, and which way to find and fix a miss?** The [prototype round](../plan/prototype-round/README.md) answers these three questions.

## During phase 3

**Which energy estimate wins inside a correction?** We recommend the solo passage first, then the overtone pattern. See
[layer math](../engine/layer-math.md).

## Before phase 6

**May we share the AI model?** Its weights have no stated license. See [tools](../engine/tools.md).

**Do we pay to sign the installers?** Windows and macOS warn people about unsigned programs. We recommend finding the
current costs first.

## Before phase 7

**Do we support Pro Tools?** It needs the AAX format. We recommend leaving it out until its terms are clear.

## After phase 6

**Do we need an MCP server?** We recommend waiting for a need. See [commands](../architecture/commands.md).
