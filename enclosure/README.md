# ASA enclosure model parts

The current Rev P ASA case exports are XZ-compressed and split into GitHub-safe parts. From the repository root, concatenate the matching parts in lexical order, test the XZ archive, then decompress:

```sh
cat enclosure/base.stl.xz.part* > base.stl.xz && xz -t base.stl.xz && xz -dc base.stl.xz > base.stl
cat enclosure/top.stl.xz.part* > top.stl.xz && xz -t top.stl.xz && xz -dc top.stl.xz > top.stl
cat enclosure/base.step.xz.part* > base.step.xz && xz -t base.step.xz && xz -dc base.step.xz > base.step
cat enclosure/top.step.xz.part* > top.step.xz && xz -t top.step.xz && xz -dc top.step.xz > top.step
```

Compressed-file SHA-256:
- base.stl.xz: `9db43bafee28c693b1916f00e60e67c7fecd019cb5f2e0ae633a8ba6235ca9b1`
- top.stl.xz: `e733588c52f8098c0dfc1e4488c2fc81a87f53e8fb4e5208a0e691ec1032dca6`
- base.step.xz: `0b2efb219d813e85728fb7f85eee7d4efd4d2f51c7b1d8650c6f1407c2c61c0c`
- top.step.xz: `829f5b3c8d6b7bd5d12ff5a7bdc51d26c4d69364ca5ede530a7e6760f6521b7e`

36/36 enclosure checks pass. Prototype only; measure the real heatsink and mounting hardware before printing the final case.