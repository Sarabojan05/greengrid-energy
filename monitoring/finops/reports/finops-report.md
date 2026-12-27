# GreenGrid Energy – AWS FinOps Report

**Assessment date:** 25 December 2026
**Region:** ap-south-1
**Cost source:** AWS Cost Explorer

## 1. Cost Explorer Results

| Period | Unblended Cost (USD) |
|---|---:|
| 25 Nov – 1 Dec 2026 | -0.0000005549 |
| 1 Dec – 25 Dec 2026 | -0.000003132 |

Note: These are reported net adjustments/credits. They do not establish that all AWS resources are free. Billing data may also be delayed.

## 2. EC2 Inventory

- Total instances: 11
- Running instances: 1
- Stopped instances: 10
- GreenGrid application instance: i-03cc166eb09f4555a
- Instance type: t3.micro

## 3. EBS Storage

- Total volumes: 13
- Total provisioned storage: 120 GiB
- Attached volumes: 11
- Unattached volumes: 2

Unattached volumes may continue to incur storage charges.

## 4. Elastic IP Inventory

- Allocated addresses: 3
- Associated addresses: 0
- Unassociated addresses: 3

Unassociated public IPv4 addresses may incur charges.

## 5. Networking

- NAT Gateways found: 0

## 6. S3 Storage

Two inspected buckets:
- sarabojan-greengrid-storage-89c5f768a38a3dcf20272d2f7c
- greengrid-868859238853-ap-south-1-ce22ce

Both contained zero objects and zero bytes at inspection time.

## 7. CloudWatch Monitoring

| Alarm | State |
|---|---|
| GreenGrid-EC2-High-CPU | OK |
| GreenGrid-EC2-Status-Check-Failed | OK |

## 8. Cost Optimization Recommendations

1. Review the 2 unattached EBS volumes and confirm ownership before any cleanup.
2. Review the 3 unassociated Elastic IP addresses and confirm they are not required.
3. Review stopped EC2 instances and their attached storage.
4. Review empty S3 buckets before deciding whether they are still needed.
5. Continue monitoring EC2 CPU and status-check alarms.
6. Recheck Cost Explorer after billing data has updated.
7. Preserve required project resources until demonstration and submission are complete.

## 9. Safety and Governance

No AWS resources were deleted or modified during this assessment.

All cleanup recommendations require ownership verification and explicit approval.

## 10. Conclusion

The GreenGrid environment has functioning CloudWatch alarms and a documented AWS resource inventory. The assessment identified potential storage and public IPv4 cost optimizations. Actual savings must be confirmed through billing data before cleanup.
