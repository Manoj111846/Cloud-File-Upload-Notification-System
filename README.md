# Cloud File Upload and Notification System

An AWS serverless-notification workflow with a Flask upload page hosted on EC2. Infrastructure is provisioned using an AWS CloudFormation YAML template.

## Architecture

**EC2 Flask application → Amazon S3 → AWS Lambda → Amazon SNS → Plain-text email**

1. A user selects a permitted file on the Flask webpage.
2. Flask validates the file and uploads it to the private S3 bucket under `uploads/`.
3. An S3 `ObjectCreated` event invokes the Lambda function.
4. Lambda formats a readable notification and publishes it to the SNS topic.
5. SNS sends the notification to the confirmed email subscription.

### Architecture Evolution (Before vs. After Lambda Change Set)

| Initial Workflow (Raw S3 JSON Email) | Updated Workflow (Lambda Plain-Text Email) |
| :---: | :---: |
| ![Old YAML Architecture](screenshots/05_architecture_old_yaml.png) | ![New YAML Architecture with Lambda](screenshots/06_architecture_new_yaml_lambda.png) |

## AWS services

- AWS CloudFormation (YAML infrastructure deployment & change sets)
- Amazon EC2 (Amazon Linux 2023; Flask and Gunicorn)
- Amazon S3 (private object storage with server-side encryption)
- AWS Lambda (S3 event processor)
- Amazon SNS (email notification)
- IAM, VPC, subnet, internet gateway, route table, and security group
- Amazon CloudWatch Logs (Lambda execution logs)

## Repository structure

```text
Cloud-File-Upload-Notification-System/
├── cloudformation/
│   └── template.yaml
├── ec2/
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
├── lambda/
│   └── lambda_function.py
├── screenshots/
│   ├── 01_cloudformation_stack_create_complete.jpg
│   ├── 02_sns_subscription_confirmation_email.jpg
│   ├── 03_ec2_upload_page_success.png
│   ├── 04_sns_raw_json_notification_email.jpg
│   ├── 05_architecture_old_yaml.png
│   ├── 06_architecture_new_yaml_lambda.png
│   ├── 07_cloudformation_lambda_changeset.jpg
│   ├── 08_sns_plain_text_lambda_notification_email.jpg
│   └── README.txt
└── README.md
```

## Deployment

1. Sign in to the AWS Console and select **US East (N. Virginia) — `us-east-1`**.
2. Open **CloudFormation** and create a stack using `cloudformation/template.yaml`.
3. Supply the required parameters:
   - A globally unique bucket name beginning with `cfn-file-upload-`
   - An email address you can confirm for the SNS subscription
   - Your public IPv4 address with `/32` for restricted HTTP access
   - Other optional environment/versioning/tag parameters as required
4. Wait for the stack to reach `CREATE_COMPLETE` or `UPDATE_COMPLETE`.
5. Confirm the SNS email subscription from the message sent by AWS.
6. Open the application URL from the CloudFormation stack outputs.
7. Upload a harmless test file with an allowed extension (`.txt`, `.pdf`, `.png`, `.jpg`, `.jpeg`).
8. Confirm the object appears in S3 and the plain-text notification arrives by email.
9. Review the Lambda log group in CloudWatch Logs.
10. Run CloudFormation drift detection and verify the stack is `IN_SYNC`.

> The template includes a CloudFormation-managed EC2 bootstrap script. The extracted `ec2/` files are provided as readable, separate source files for repository review; the EC2 instance installs and runs the inline version during deployment.

## Security notes

- The S3 bucket blocks public access and uses SSE-S3 encryption.
- EC2 uses an IAM instance profile and temporary role credentials; no access keys are embedded in the application.
- The EC2 role is limited to `s3:PutObject` for the `uploads/` prefix.
- The web security group restricts inbound HTTP to the configured `/32` address.
- The upload page limits file size and accepted extensions and performs basic file-signature checks. These checks are not malware scanning.
- This training template uses HTTP as specified for the lab. Do not use it for production or upload sensitive files without adding HTTPS, authentication, malware scanning, and stronger operational controls.
- Review parameter values before deploying. Bucket names must be globally unique.

## Evidence screenshots

### 1. CloudFormation Stack (`CREATE_COMPLETE`)
![CloudFormation Stack Create Complete](screenshots/01_cloudformation_stack_create_complete.jpg)

### 2. SNS Email Subscription Confirmation
![SNS Subscription Confirmation Email](screenshots/02_sns_subscription_confirmation_email.jpg)

### 3. EC2 Flask Web Application — File Upload Success
![EC2 Upload Page Success](screenshots/03_ec2_upload_page_success.png)

### 4. Initial SNS Notification (Raw S3 JSON Event)
![SNS Raw JSON Notification Email](screenshots/04_sns_raw_json_notification_email.jpg)

### 5. CloudFormation Change Set (`lambda-integration-changeset`)
![CloudFormation Lambda Change Set](screenshots/07_cloudformation_lambda_changeset.jpg)

### 6. Final SNS Notification (Formatted Plain-Text Email via Lambda)
![SNS Plain-Text Lambda Notification Email](screenshots/08_sns_plain_text_lambda_notification_email.jpg)

## Cleanup

When the lab is complete and evidence is saved, delete the CloudFormation stack to avoid ongoing AWS charges. Confirm that you no longer need the bucket contents before deleting the stack.

## Region

`us-east-1` — US East (N. Virginia)
