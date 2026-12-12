# Multi-platform build definition for every service in this repo.
#
#   docker buildx bake                 # build both platforms for all services
#   docker buildx bake video-service   # build a single service
#   docker buildx bake --push          # build and push all tags to the registry
#
# amd64 is built natively. arm64 is emulated through QEMU on runners that lack
# a native arm64 node, so make sure a QEMU/binfmt handler is registered
# (`docker/setup-qemu-action` in CI, `docker run --privileged --rm tonistiigi/binfmt
#  --install arm64` locally) before building arm64 on an amd64 host.

variable "REGISTRY" {
  default = "bolympio"
}

# Tag applied to every image when `--set` is not used. Override from the
# command line with `--set "*.tags=..."` or from CI with the metadata action.
variable "TAG" {
  default = "main"
}

group "default" {
  targets = ["video-service", "openface-service", "decision-service"]
}

target "_common" {
  dockerfile = "Dockerfile"
  platforms  = ["linux/amd64", "linux/arm64"]
}

target "video-service" {
  inherits = ["_common"]
  context  = "./video-service"
  tags     = ["${REGISTRY}/video-service:${TAG}"]
}

target "openface-service" {
  inherits = ["_common"]
  context  = "./openface-service"
  tags     = ["${REGISTRY}/openface-service:${TAG}"]
}

target "decision-service" {
  inherits = ["_common"]
  context  = "./decision-service"
  tags     = ["${REGISTRY}/decision-service:${TAG}"]
}
