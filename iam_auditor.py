import boto3

print("[Cloud Lab] Connecting to AWS Identity Infrastructure...")

try:
	# Initialize the AWS IAM Client session with your secure keys
	iam_client = boto3.client(
	    'iam',
	    aws_access_key_id='YOUR_ACCESS_KEY_ID_HERE',
	    aws_secret_access_key='YOUR_SECRET_ACCESS_KEY_HERE',
	    region_name='us-east-1'
	)

	print("🔍 [Phase 1] Scanning active cloud user directories for risk profiles...")
	users_response = iam_client.list_users()

	print("\n--- Cloud Lab IAM Security Audit Report ---")

	# Iterate through every user in your AWS sandbox environment
	for user in users_response['Users']:
	    username = user['UserName']
	    print(f"\n👤 Auditing User Account: {username}")

	    # Rule Check: Multi-Factor Authentication (MFA) Policy Verification 
	    mfa_response = iam_client.list_mfa_devices(UserName=username)
	    if not mfa_response['MFADevices']:
	        print(f"⚠️  [CRITICAL RISK] User '{username}' is missing Multi-Factor Authentication (MFA)!")
	    else:
	        print(f"✅ [COMPLIANT] MFA security parameters active for '{username}'.")

	    # Rule Check: Access Key Exposure Audit
	    keys_response = iam_client.list_access_keys(UserName=username)
	    for key in keys_response['AccessKeyMetadata']:
	        print(f"🆔 Active Access Key ID: {key['AccessKeyId']} (Status: {key['Status']})")

except Exception as e:
    print(f"❌ [Authentication Error] Connection to cloud console failed: {e}")

