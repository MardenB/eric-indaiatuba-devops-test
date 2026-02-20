# EX2: CI/CD Pipeline Construction (Jenkins, Tekton, or GitLab)

## Objective
This exercise evaluates your proficiency with modern CI/CD pipelines, specifically handling dynamic stage generation, looping constructs, and scoping.

## Scenario
You must implement a pipeline that reads a configuration file (`config.json`) and deploys an application to multiple targets simultaneously. 

You have the choice of completing **ONE** of the following options:

### Option A: Jenkins (Repair & Enhance)
The provided `Jenkinsfile` attempts to do this but is broken and inefficient.
1.  **Fix Parsing**: Ensure `pipelineConfig` is correctly loaded.
2.  **Dynamic Parallel Stages**: The current `Deploy` stage uses a basic `for` loop inside a script block, which runs sequentially. You must rewrite the `Deploy` stage to generate *proper* dynamic parallel stages based on the `deploy_targets` array in `config.json`. Each target must be its own visible stage in the Jenkins UI.
3.  **Timeout**: Apply a `global_timeout_minutes` from `config.json` to the entire pipeline.
4.  **Error Handling**: Add a `post` section.

### Option B: GitLab CI (Repair & Enhance)
The provided `.gitlab-ci.yml` attempts to read `config.json` but does not correctly implement the parallel execution loop for dynamic jobs.
1.  **Dynamic Environments**: The current script tries to loop within a single job. You must fix it by utilizing GitLab CI features (like dynamic child pipelines via `trigger` or `parallel:matrix`) to deploy to all targets defined in `config.json` as separate, parallel GitLab jobs.
2.  **Timeout**: The current job-level timeout is hardcoded. Ensure the global sequence respects the `global_timeout_minutes` from `config.json`.

### Option C: Tekton (Repair & Enhance)
The provided `tekton/` directory contains a broken `pipeline.yaml` and `pipelinerun.yaml`.
1.  **Iterative Deployment**: The current `pipeline.yaml` only executes a single hardcoded task. Construct or modify the Tekton Pipeline so that it can iterate over the targets dynamically read from `config.json`. You may use Tekton Custom Tasks (like `cel` or `foreach` if available in your assumed cluster) or standard matrix pipelines to simulate parallel multi-cluster deployment.
2.  **Parameter Passing**: Fix the broken parameter passing from the PipelineRun to the tasks.

## Deliverables
1. **Choose ONE option** and provide the fully functioning pipeline file(s) for that choice.
2. Ensure you do not hardcode the regions or environments; they must be dynamic based on the shape of `config.json`.

**Note:** Ensure your dynamic generation logic does not hardcode targets. It must scale dynamically if `config.json` gains 50 more deployment targets. Additionally, all dynamically generated CI/CD stage names or job names MUST be formatted exactly as `deployment-target-[REGION]-[ENVIRONMENT]` (e.g., `deployment-target-us-east-1-dev`).
