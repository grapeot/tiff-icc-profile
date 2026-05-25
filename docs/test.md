# Test Plan

## Unit Tests

Tests create small temporary TIFF files with Pillow, run the core embed operation, and verify that the resulting TIFF contains ICC profile bytes.

## CLI Tests

CLI tests call `main()` directly and verify both correction and inspection behavior without shelling out.

## Manual Verification

For a real untagged TIFF, run:

```bash
tiff-icc inspect still.tiff
tiff-icc still.tiff still_tagged.tiff
tiff-icc inspect still_tagged.tiff
```

The final inspection should show `has_icc_profile=true` and a non-zero `icc_profile_bytes` value. Open the tagged TIFF in the target photo processor and compare it against the Resolve viewer.

## Integration Tests

No live integration tests exist yet because the first version has no external service dependency and uses generated TIFF fixtures.
