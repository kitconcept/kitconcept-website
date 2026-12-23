# syntax=docker/dockerfile:1
ARG VOLTO_VERSION=latest
FROM plone/frontend-builder:${VOLTO_VERSION} AS builder

COPY --chown=node packages/kitconcept-website/ /app/packages/kitconcept-website/
COPY --chown=node volto.config.js package.json mrs.developer.json pnpm-workspace.yaml pnpm-lock.yaml /app/

RUN --mount=type=cache,id=pnpm,target=/app/.pnpm-store,uid=1000 <<EOT
    set -e
    pnpm dlx mrs-developer missdev --no-config --fetch-https
    # CI=true keeps pnpm from asking to recreate the image's node_modules: there's
    # no TTY here. Don't export it, the build would treat warnings as errors.
    CI=true pnpm install --frozen-lockfile
    pnpm build:deps
    pnpm build
    # Remove devDependencies from node_modules/.pnpm before copying to runtime
    CI=true pnpm prune --prod
EOT

FROM plone/frontend-prod-config:${VOLTO_VERSION}

LABEL maintainer="kitconcept GmbH <info@kitconcept.com>" \
      org.label-schema.name="kitconcept-website-frontend" \
      org.label-schema.description="kitconcept Site frontend image." \
      org.label-schema.vendor="kitconcept GmbH"

# Upgrades pnpm to the latest version globally
RUN corepack install -g pnpm

COPY --from=builder /app/ /app/

# Specifically install and uses the package manager configured in the local project
RUN corepack install
