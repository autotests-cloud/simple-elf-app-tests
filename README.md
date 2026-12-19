# simple-elf-app-tests

Java autotests for the **simple-elf** student contour. CI is **GitLab CI** in
[qa-guru/simple-elf-app-tests](https://gitlab.qa.guru/qa-guru/simple-elf-app-tests) —
no Jenkins job is required for the canonical run.

| Link | Role |
|------|------|
| [GitLab project](https://gitlab.qa.guru/qa-guru/simple-elf-app-tests) | repository + CI pipelines |
| [GitLab pipelines](https://gitlab.qa.guru/qa-guru/simple-elf-app-tests/-/pipelines) | e2e + Sonar + Allure 3 artifact |
| [SonarQube](https://sonar.qa.guru/dashboard?id=student-simple-elf-app-tests) | static analysis + quality gate `qa-guru-default` |
| [Grafana](https://grafana.qa.guru/d/load-sut-observer/load-sut-observer?var-cell=backend-java-spring) | target app observability (SSO Viewer) |
| [Jira MUL-109](https://jira.qa.guru/browse/MUL-109) | `@Issue("MUL-109")` on `tests.e2e.LoginTests` |
| [TestOps 5482](https://allure.qa.guru/project/5482) | launch upload (owner `simple-elf`) |
| [Confluence TZ](https://confluence.qa.guru/pages/viewpage.action?pageId=19398665) | student task |
| Target app | [autotests.ai/stack](https://autotests.ai/stack/backend-java-spring/frontend-typescript-react/) |

## Layout

| Path | Role |
|------|------|
| `tests/` | Selenide + JUnit 5 + Allure 3 — Gradle pyramid (`testE2e`, `testApi`, …) |
| `.gitlab-ci.yml` | canonical CI: one e2e smoke, Sonar scan/gate, TestOps upload, Allure 3 artifact |
| `scripts/sonar-gate-wait.py` | canonical Sonar quality-gate poll by `analysisId` |
| `frontend/css/tokens.css` | canonical design-token fixture for standalone unit tests |

Full etalon stack (backend, frontend, deploy) lives in
[autotests-ai/autotests-ai-multistack-app](https://github.com/autotests-ai/autotests-ai-multistack-app).

## Local smoke (e2e)

```bash
cd tests
npm ci
./gradlew testE2e -Denv=multistack_prod_e2e \
  -DbaseUrl=https://autotests.ai/stack/backend-java-spring/frontend-typescript-react/ \
  -DapiBaseUrl=https://autotests.ai/stack/backend-java-spring/
```

GitLab CI runs a single e2e:
`tests.e2e.LoginTests.shouldShowValidationErrorWhenUsernameIsEmpty` with full Selenoid attachments.

The `sonar` job runs `./gradlew testUnit sonar`, uploads analysis to
`student-simple-elf-app-tests` and waits for the `qa-guru-default` quality gate by
the current `analysisId`.
