    # Upstream Review: google/gvisor

    ## Why this source matters

    Application Kernel for Containers

    ## Open issues sampled

    - #12917: [gvisor/kvm crash on Arm64](https://github.com/google/gvisor/issues/12917)
- #12916: [Compilation incompatibility with Go 1.26: other declaration of `WaitReasonSelect`, `WaitReasonChanReceive`, and `WaitReasonSemacquire`](https://github.com/google/gvisor/issues/12916)
- #12877: [nvproxy: Support NVIDIA (GH200/GB200) GPUs — missing UVM ioctls and broken ATS initialization](https://github.com/google/gvisor/issues/12877)

    ## Open pull requests sampled

    - #12992: [gofer: don't cache directory inodes in inodeByKey on restore](https://github.com/google/gvisor/pull/12992)
- #12991: [arch/x86: allow partial PTRACE_GETREGSET NT_PRSTATUS reads](https://github.com/google/gvisor/pull/12991)
- #12990: [gofer: don't cache directory inodes in inodeByKey on restore](https://github.com/google/gvisor/pull/12990)

    ## Derivative angle

    AI Workload Sandbox Assurance exists to close the productization gap around this upstream by centering a real user, a concrete workflow, and a deployable application surface.
