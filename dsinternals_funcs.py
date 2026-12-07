"""مولّد تلقائياً — مكتبة dsinternals لـ APL.

مكتبة dsinternals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dsinternals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DSINTERNALS_FUNCS = {
    "دسينتيرنالس_داتاستور_سيستيم_أعلام_سيستيم_أعلام": "dsinternals.datastore.SystemFlags.SystemFlags",
    "دسينتيرنالس_داتاستور_ينومس_اتريبوت_سيستيم_أعلام_اتريبوت_سيستيم_أعلام": "dsinternals.datastore.enums.AttributeSystemFlags.AttributeSystemFlags",
    "دسينتيرنالس_داتاستور_ينومس_اتريبوت_وم_سينتاكس_اتريبوت_وم_سينتاكس": "dsinternals.datastore.enums.AttributeOmSyntax.AttributeOmSyntax",
    "دسينتيرنالس_داتاستور_ينومس_بيك_قائمة_أعلام_بيك_قائمة_أعلام": "dsinternals.datastore.enums.PekListFlags.PekListFlags",
    "دسينتيرنالس_داتاستور_ينومس_بيك_قائمة_فيرسيون_بيك_قائمة_فيرسيون": "dsinternals.datastore.enums.PekListVersion.PekListVersion",
    "دسينتيرنالس_داتاستور_ينومس_داتاباس_حالة_داتاباس_حالة": "dsinternals.datastore.enums.DatabaseState.DatabaseState",
    "دسينتيرنالس_داتاستور_ينومس_دومين_كونترولير_خيارات_دومين_كونترولير_خيارات": "dsinternals.datastore.enums.DomainControllerOptions.DomainControllerOptions",
    "دسينتيرنالس_داتاستور_ينومس_سيرتش_أعلام_سيرتش_أعلام": "dsinternals.datastore.enums.SearchFlags.SearchFlags",
    "دسينتيرنالس_داتاستور_ينومس_فونكتيونال_ليفيل_فونكتيونال_ليفيل": "dsinternals.datastore.enums.FunctionalLevel.FunctionalLevel",
    "دسينتيرنالس_داتاستور_ينومس_لينك_نوع_لينك_نوع": "dsinternals.datastore.enums.LinkType.LinkType",
    "دسينتيرنالس_ريبليكاتيون_ربكبروتوكول_ربك_بروتوكول": "dsinternals.replication.rpcprotocol.RpcProtocol",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_دومين_اكسيس_ماسك_سام_دومين_اكسيس_ماسك": "dsinternals.sam.interop.enums.SamDomainAccessMask.SamDomainAccessMask",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_دومين_باسورد_بروبيرتيس_سام_دومين_باسورد_بروبيرتيس": "dsinternals.sam.interop.enums.SamDomainPasswordProperties.SamDomainPasswordProperties",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_دومين_ينفورماتيون_كلاس_سام_دومين_ينفورماتيون_كلاس": "dsinternals.sam.interop.enums.SamDomainInformationClass.SamDomainInformationClass",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_سيد_نوع_سام_سيد_نوع": "dsinternals.sam.interop.enums.SamSidType.SamSidType",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_سيرفير_اكسيس_ماسك_سام_سيرفير_اكسيس_ماسك": "dsinternals.sam.interop.enums.SamServerAccessMask.SamServerAccessMask",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_كومون_اكسيس_ماسك_سام_كومون_اكسيس_ماسك": "dsinternals.sam.interop.enums.SamCommonAccessMask.SamCommonAccessMask",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_وسير_اكسيس_ماسك_سام_وسير_اكسيس_ماسك": "dsinternals.sam.interop.enums.SamUserAccessMask.SamUserAccessMask",
    "دسينتيرنالس_سام_ينتيروب_ينومس_سام_وسير_ينفورماتيون_كلاس_سام_وسير_ينفورماتيون_كلاس": "dsinternals.sam.interop.enums.SamUserInformationClass.SamUserInformationClass",
    "دسينتيرنالس_سام_ينتيروب_ينومس_لسا_بوليسي_اكسيس_ماسك_لسا_بوليسي_اكسيس_ماسك": "dsinternals.sam.interop.enums.LsaPolicyAccessMask.LsaPolicyAccessMask",
    "دسينتيرنالس_سام_ينتيروب_ينومس_لسا_بوليسي_ينفورماتيون_كلاس_لسا_بوليسي_ينفورماتيون_كلاس": "dsinternals.sam.interop.enums.LsaPolicyInformationClass.LsaPolicyInformationClass",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_DN_ويث_بيناري": "dsinternals.common.data.DNWithBinary.DNWithBinary",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_DN_ويث_بيناري_إلى_نص": "dsinternals.common.data.DNWithBinary.DNWithBinary.toString",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_DN_ويث_بيناري_فروم_راو_DN_ويث_بيناري": "dsinternals.common.data.DNWithBinary.DNWithBinary.fromRawDNWithBinary",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_يمبتي_راو_DN_ويث_بيناري": "dsinternals.common.data.DNWithBinary.EmptyRawDNWithBinary",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_ينفاليد_بيناري_بيانات_طول": "dsinternals.common.data.DNWithBinary.InvalidBinaryDataLength",
    "دسينتيرنالس_كومون_بيانات_DN_ويث_بيناري_ينفاليد_رقم_من_أجزاء_ين_راو_DN_ويث_بيناري": "dsinternals.common.data.DNWithBinary.InvalidNumberOfPartsInRawDNWithBinary",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_سام_اكاونت_نوع_سام_اكاونت_نوع": "dsinternals.common.data.principals.SamAccountType.SamAccountType",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_كيربيروس_بر_اوثينتيكاتيون_نوع_كيربيروس_بر_اوثينتيكاتيون_نوع": "dsinternals.common.data.principals.KerberosPreAuthenticationType.KerberosPreAuthenticationType",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_كيربيروس_تيكيت_علم_كيربيروس_تيكيت_علم": "dsinternals.common.data.principals.KerberosTicketFlag.KerberosTicketFlag",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_كيربيروس_مفتاح_نوع_كيربيروس_مفتاح_نوع": "dsinternals.common.data.principals.KerberosKeyType.KerberosKeyType",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_كيربيروس_ينكريبتيون_نوع_كيربيروس_ينكريبتيون_نوع": "dsinternals.common.data.principals.KerberosEncryptionType.KerberosEncryptionType",
    "دسينتيرنالس_كومون_بيانات_برينسيبالس_وسير_اكاونت_كونترول_وسير_اكاونت_كونترول": "dsinternals.common.data.principals.UserAccountControl.UserAccountControl",
    "دسينتيرنالس_كومون_بيانات_دبابي_DPAPI_باكوب_مفتاح_نوع_DPAPI_باكوب_مفتاح_نوع": "dsinternals.common.data.dpapi.DPAPIBackupKeyType.DPAPIBackupKeyType",
    "دسينتيرنالس_كومون_بيانات_دبابي_روميد_كريدينتيال_أعلام_روميد_كريدينتيال_أعلام": "dsinternals.common.data.dpapi.RoamedCredentialFlags.RoamedCredentialFlags",
    "دسينتيرنالس_كومون_بيانات_دبابي_روميد_كريدينتيال_نوع_روميد_كريدينتيال_نوع": "dsinternals.common.data.dpapi.RoamedCredentialType.RoamedCredentialType",
    "دسينتيرنالس_كومون_بيانات_ستشيما_اتريبوت_سينتاكس_اتريبوت_سينتاكس": "dsinternals.common.data.schema.AttributeSyntax.AttributeSyntax",
    "دسينتيرنالس_كومون_بيانات_هيلو_فولوم_نوع_فولوم_نوع": "dsinternals.common.data.hello.VolumeType.VolumeType",
    "دسينتيرنالس_كومون_بيانات_هيلو_فيدو_COSE_COSE": "dsinternals.common.data.hello.fidoCOSE.COSE",
    "دسينتيرنالس_كومون_بيانات_هيلو_فيدو_اوثينتيكاتور_أعلام_اوثينتيكاتور_أعلام": "dsinternals.common.data.hello.fidoAuthenticatorFlags.AuthenticatorFlags",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_فولوم_نوع_كوستوم_مفتاح_ينفورماتيون_فولوم_نوع": "dsinternals.common.data.hello.CustomKeyInformationVolumeType.CustomKeyInformationVolumeType",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_كوستوم_مفتاح_ينفورماتيون": "dsinternals.common.data.hello.CustomKeyInformation.CustomKeyInformation",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_كوستوم_مفتاح_ينفورماتيون_إلى_بيت_اري": "dsinternals.common.data.hello.CustomKeyInformation.CustomKeyInformation.toByteArray",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_كوستوم_مفتاح_ينفورماتيون_إلى_قاموس": "dsinternals.common.data.hello.CustomKeyInformation.CustomKeyInformation.toDict",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_كوستوم_مفتاح_ينفورماتيون_فروم_بلوب": "dsinternals.common.data.hello.CustomKeyInformation.CustomKeyInformation.fromBlob",
    "دسينتيرنالس_كومون_بيانات_هيلو_كوستوم_مفتاح_ينفورماتيون_كوستوم_مفتاح_ينفورماتيون_فروم_قاموس": "dsinternals.common.data.hello.CustomKeyInformation.CustomKeyInformation.fromDict",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_أعلام_مفتاح_أعلام": "dsinternals.common.data.hello.KeyFlags.KeyFlags",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_ساورك_مفتاح_ساورك": "dsinternals.common.data.hello.KeySource.KeySource",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_سترينجث_مفتاح_سترينجث": "dsinternals.common.data.hello.KeyStrength.KeyStrength",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_فيرسيون_مفتاح_كريدينتيال_فيرسيون": "dsinternals.common.data.hello.KeyCredentialVersion.KeyCredentialVersion",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال": "dsinternals.common.data.hello.KeyCredential.KeyCredential",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_إلى_DN_ويث_بيناري": "dsinternals.common.data.hello.KeyCredential.KeyCredential.toDNWithBinary",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_إلى_بيت_اري": "dsinternals.common.data.hello.KeyCredential.KeyCredential.toByteArray",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_إلى_قاموس": "dsinternals.common.data.hello.KeyCredential.KeyCredential.toDict",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_إلى_نص": "dsinternals.common.data.hello.KeyCredential.KeyCredential.toString",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_شو": "dsinternals.common.data.hello.KeyCredential.KeyCredential.show",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_فروم_DN_ويث_بيناري": "dsinternals.common.data.hello.KeyCredential.KeyCredential.fromDNWithBinary",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_فروم_X_509_سيرتيفيكات_2": "dsinternals.common.data.hello.KeyCredential.KeyCredential.fromX509Certificate2",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_فروم_قاموس": "dsinternals.common.data.hello.KeyCredential.KeyCredential.fromDict",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_مفتاح_كريدينتيال_فيريفي_هاش": "dsinternals.common.data.hello.KeyCredential.KeyCredential.verifyHash",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_كريدينتيال_ينتري_نوع_مفتاح_كريدينتيال_ينتري_نوع": "dsinternals.common.data.hello.KeyCredentialEntryType.KeyCredentialEntryType",
    "دسينتيرنالس_كومون_بيانات_هيلو_مفتاح_وساج_مفتاح_وساج": "dsinternals.common.data.hello.KeyUsage.KeyUsage",
    "دسينتيرنالس_كومون_بيانات_ينستانك_نوع_ينستانك_نوع": "dsinternals.common.data.InstanceType.InstanceType",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال_إلى_راو_بايتات": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial.toRawBytes",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال_إلى_قاموس": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial.toDict",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال_شو": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial.show",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال_فروم_راو_بايتات": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial.fromRawBytes",
    "دسينتيرنالس_كومون_كريبتوجرافي_RSA_مفتاح_ماتيريال_RSA_مفتاح_ماتيريال_فروم_قاموس": "dsinternals.common.cryptography.RSAKeyMaterial.RSAKeyMaterial.fromDict",
    "دسينتيرنالس_كومون_كريبتوجرافي_X_509_سيرتيفيكات_2_X_509_سيرتيفيكات_2": "dsinternals.common.cryptography.X509Certificate2.X509Certificate2",
    "دسينتيرنالس_كومون_كريبتوجرافي_X_509_سيرتيفيكات_2_X_509_سيرتيفيكات_2_يكسبورت_PEM": "dsinternals.common.cryptography.X509Certificate2.X509Certificate2.ExportPEM",
    "دسينتيرنالس_كومون_كريبتوجرافي_X_509_سيرتيفيكات_2_X_509_سيرتيفيكات_2_يكسبورت_PFX": "dsinternals.common.cryptography.X509Certificate2.X509Certificate2.ExportPFX",
    "دسينتيرنالس_كومون_كريبتوجرافي_X_509_سيرتيفيكات_2_X_509_سيرتيفيكات_2_يكسبورت_RSA_بوبليك_مفتاح_B_كريبت": "dsinternals.common.cryptography.X509Certificate2.X509Certificate2.ExportRSAPublicKeyBCrypt",
    "دسينتيرنالس_كومون_كريبتوجرافي_X_509_سيرتيفيكات_2_X_509_سيرتيفيكات_2_يكسبورت_RSA_بوبليك_مفتاح_DER": "dsinternals.common.cryptography.X509Certificate2.X509Certificate2.ExportRSAPublicKeyDER",
    "دسينتيرنالس_كومون_كريبتوجرافي_بريفات_مفتاح_ينكريبتيون_نوع_بريفات_مفتاح_ينكريبتيون_نوع": "dsinternals.common.cryptography.PrivateKeyEncryptionType.PrivateKeyEncryptionType",
    "دسينتيرنالس_كومون_كريبتوجرافي_سيكريت_ينكريبتيون_نوع_سيكريت_ينكريبتيون_نوع": "dsinternals.common.cryptography.SecretEncryptionType.SecretEncryptionType",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_ريجيستري_مفتاح_ريغتس_ريجيستري_مفتاح_ريغتس": "dsinternals.common.interop.enums.RegistryKeyRights.RegistryKeyRights",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نت_ستاتوس_نت_ستاتوس": "dsinternals.common.interop.enums.NtStatus.NtStatus",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_ريساورك_ديسبلي_نوع_نيت_ريساورك_ديسبلي_نوع": "dsinternals.common.interop.enums.NetResourceDisplayType.NetResourceDisplayType",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_ريساورك_سكوب_نيت_ريساورك_سكوب": "dsinternals.common.interop.enums.NetResourceScope.NetResourceScope",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_ريساورك_نوع_نيت_ريساورك_نوع": "dsinternals.common.interop.enums.NetResourceType.NetResourceType",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_ريساورك_وساج_نيت_ريساورك_وساج": "dsinternals.common.interop.enums.NetResourceUsage.NetResourceUsage",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_كانسيل_خيارات_نيت_كانسيل_خيارات": "dsinternals.common.interop.enums.NetCancelOptions.NetCancelOptions",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_نيت_كونيكت_خيارات_نيت_كونيكت_خيارات": "dsinternals.common.interop.enums.NetConnectOptions.NetConnectOptions",
    "دسينتيرنالس_كومون_ينتيروب_ينومس_وين_32_خطأ_كود_وين_32_خطأ_كود": "dsinternals.common.interop.enums.Win32ErrorCode.Win32ErrorCode",
    "دسينتيرنالس_ميكروسوفت_داتاباس_يسام_إعداد_يكونفيجسيت_إعداد_ضبط_ميرج_استثناء": "dsinternals.microsoft.database.isam.config.iconfigset.ConfigSetMergeException",
    "دسينتيرنالس_ميكروسوفت_داتاباس_يسام_إعداد_يكونفيجسيت_ميرج_روليس": "dsinternals.microsoft.database.isam.config.iconfigset.MergeRules",
    "دسينتيرنالس_ميكروسوفت_داتاباس_يسام_باوند_كريتيريا_باوند_كريتيريا": "dsinternals.microsoft.database.isam.BoundCriteria.BoundCriteria",
    "دسينتيرنالس_ميكروسوفت_داتاباس_يسام_تابل_نوع_تابل_نوع": "dsinternals.microsoft.database.isam.TableType.TableType",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_CP_JET_CP": "dsinternals.microsoft.isam.esent.interop.JET_CP.JET_CP",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_INDEX_كولومن_JET_INDEX_كولومن": "dsinternals.microsoft.isam.esent.interop.JET_INDEX_COLUMN.JET_INDEX_COLUMN",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_INDEX_كولومن_JET_INDEX_كولومن_إلى_نص": "dsinternals.microsoft.isam.esent.interop.JET_INDEX_COLUMN.JET_INDEX_COLUMN.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_INDEX_كولومن_JET_INDEX_كولومن_جلب_ناتيف_فهرس_كولومن": "dsinternals.microsoft.isam.esent.interop.JET_INDEX_COLUMN.JET_INDEX_COLUMN.GetNativeIndexColumn",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_INDEX_كولومن_جيت_ريلوب": "dsinternals.microsoft.isam.esent.interop.JET_INDEX_COLUMN.JetRelop",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_IO_بريوريتي_JET_IO_بريوريتي": "dsinternals.microsoft.isam.esent.interop.JET_IOPriority.JET_IOPriority",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_SNP_JET_SNP": "dsinternals.microsoft.isam.esent.interop.JET_SNP.JET_SNP",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_SNT_JET_SNT": "dsinternals.microsoft.isam.esent.interop.JET_SNT.JET_SNT",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_استثناء_اكتيون_JET_استثناء_اكتيون": "dsinternals.microsoft.isam.esent.interop.JET_ExceptionAction.JET_ExceptionAction",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_بارام_JET_بارام": "dsinternals.microsoft.isam.esent.interop.JET_param.JET_param",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_بريب_JET_بريب": "dsinternals.microsoft.isam.esent.interop.JET_prep.JET_prep",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_تبل_معلومات_JET_تبل_معلومات": "dsinternals.microsoft.isam.esent.interop.JET_TblInfo.JET_TblInfo",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_خطأ_معلومات_JET_خطأ_معلومات": "dsinternals.microsoft.isam.esent.interop.JET_ErrorInfo.JET_ErrorInfo",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_دب_معلومات_JET_دب_معلومات": "dsinternals.microsoft.isam.esent.interop.JET_DbInfo.JET_DbInfo",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_دبستات_JET_دبستات": "dsinternals.microsoft.isam.esent.interop.JET_dbstate.JET_dbstate",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_سيسبارام_JET_سيسبارام": "dsinternals.microsoft.isam.esent.interop.JET_sesparam.JET_sesparam",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_فيليتيب_JET_فيليتيب": "dsinternals.microsoft.isam.esent.interop.JET_filetype.JET_filetype",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_كبتيب_JET_كبتيب": "dsinternals.microsoft.isam.esent.interop.JET_cbtyp.JET_cbtyp",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_كولتيب_JET_كولتيب": "dsinternals.microsoft.isam.esent.interop.JET_coltyp.JET_coltyp",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_موف_JET_موف": "dsinternals.microsoft.isam.esent.interop.JET_Move.JET_Move",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_وبجتيب_JET_وبجتيب": "dsinternals.microsoft.isam.esent.interop.JET_objtyp.JET_objtyp",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_ورن_JET_ورن": "dsinternals.microsoft.isam.esent.interop.JET_wrn.JET_wrn",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_يدكس_معلومات_JET_يدكس_معلومات": "dsinternals.microsoft.isam.esent.interop.JET_IdxInfo.JET_IdxInfo",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_ير_JET_ير": "dsinternals.microsoft.isam.esent.interop.JET_err.JET_err",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_يركات_JET_يركات": "dsinternals.microsoft.isam.esent.interop.JET_ERRCAT.JET_ERRCAT",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_JET_يفينت_تسجيل_ليفيلس_JET_يفينت_تسجيل_ليفيلس": "dsinternals.microsoft.isam.esent.interop.JET_EventLoggingLevels.JET_EventLoggingLevels",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_ليجاسي_ملف_ناميس_ليجاسي_ملف_ناميس": "dsinternals.microsoft.isam.esent.interop.LegacyFileNames.LegacyFileNames",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_وبجيكت_معلومات_أعلام_وبجيكت_معلومات_أعلام": "dsinternals.microsoft.isam.esent.interop.ObjectInfoFlags.ObjectInfoFlags",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_وبجيكت_معلومات_جربيت_وبجيكت_معلومات_جربيت": "dsinternals.microsoft.isam.esent.interop.ObjectInfoGrbit.ObjectInfoGrbit",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.Attribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_بيست_فيت_مابينج_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.BestFitMappingAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_بيست_فيت_مابينج_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.BestFitMappingAttribute.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_ريليابيليتي_كونتراكت_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.ReliabilityContractAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_ريليابيليتي_كونتراكت_اتريبوت_جلب_سير": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.ReliabilityContractAttribute.getCer",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_ريليابيليتي_كونتراكت_اتريبوت_جلب_كونسيستينسي": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.ReliabilityContractAttribute.getConsistency",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سوبريس_ونماناجيد_كود_سيكوريتي_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SuppressUnmanagedCodeSecurityAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سوبريس_ونماناجيد_كود_سيكوريتي_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SuppressUnmanagedCodeSecurityAttribute.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سير": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.Cer",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سيرياليزابل_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SerializableAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سيرياليزابل_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SerializableAttribute.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سيكوريتي_اكتيون": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SecurityAction",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سيكوريتي_بيرميسيون_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SecurityPermissionAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_سيكوريتي_بيرميسيون_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.SecurityPermissionAttribute.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_كوم_فيسيبل_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.ComVisibleAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_كوم_فيسيبل_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.ComVisibleAttribute.toString",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_كونسيستينسي": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.Consistency",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_نون_سيرياليزيد_اتريبوت": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.NonSerializedAttribute",
    "دسينتيرنالس_ميكروسوفت_يسام_يسينت_ينتيروب_يسينت_يسينتستوباتريبوتيس_نون_سيرياليزيد_اتريبوت_إلى_نص": "dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes.NonSerializedAttribute.toString",
    "دسينتيرنالس_وتيلس_كومبوت_مفتاح_يدينتيفير": "dsinternals.Utils.ComputeKeyIdentifier",
    "دسينتيرنالس_وتيلس_كومبوت_هاش": "dsinternals.Utils.ComputeHash",
    "دسينتيرنالس_وتيلس_كونفيرت_إلى_بيناري_وقت": "dsinternals.Utils.ConvertToBinaryTime",
    "دسينتيرنالس_وتيلس_كونفيرت_إلى_بيناري_يدينتيفير": "dsinternals.Utils.ConvertToBinaryIdentifier",
    "دسينتيرنالس_وتيلس_كونفيرت_فروم_بيناري_وقت": "dsinternals.Utils.ConvertFromBinaryTime",
    "دسينتيرنالس_وتيلس_كونفيرت_فروم_بيناري_يدينتيفير": "dsinternals.Utils.ConvertFromBinaryIdentifier",
}

DSINTERNALS_CONSTS = {
}

IMPORT_MODULES = ['dsinternals', 'dsinternals.Utils', 'dsinternals.common.cryptography.PrivateKeyEncryptionType', 'dsinternals.common.cryptography.RSAKeyMaterial', 'dsinternals.common.cryptography.SecretEncryptionType', 'dsinternals.common.cryptography.X509Certificate2', 'dsinternals.common.data.DNWithBinary', 'dsinternals.common.data.InstanceType', 'dsinternals.common.data.dpapi.DPAPIBackupKeyType', 'dsinternals.common.data.dpapi.RoamedCredentialFlags', 'dsinternals.common.data.dpapi.RoamedCredentialType', 'dsinternals.common.data.hello.CustomKeyInformation', 'dsinternals.common.data.hello.CustomKeyInformationVolumeType', 'dsinternals.common.data.hello.KeyCredential', 'dsinternals.common.data.hello.KeyCredentialEntryType', 'dsinternals.common.data.hello.KeyCredentialVersion', 'dsinternals.common.data.hello.KeyFlags', 'dsinternals.common.data.hello.KeySource', 'dsinternals.common.data.hello.KeyStrength', 'dsinternals.common.data.hello.KeyUsage', 'dsinternals.common.data.hello.VolumeType', 'dsinternals.common.data.hello.fidoAuthenticatorFlags', 'dsinternals.common.data.hello.fidoCOSE', 'dsinternals.common.data.principals.KerberosEncryptionType', 'dsinternals.common.data.principals.KerberosKeyType', 'dsinternals.common.data.principals.KerberosPreAuthenticationType', 'dsinternals.common.data.principals.KerberosTicketFlag', 'dsinternals.common.data.principals.SamAccountType', 'dsinternals.common.data.principals.UserAccountControl', 'dsinternals.common.data.schema.AttributeSyntax', 'dsinternals.common.interop.enums.NetCancelOptions', 'dsinternals.common.interop.enums.NetConnectOptions', 'dsinternals.common.interop.enums.NetResourceDisplayType', 'dsinternals.common.interop.enums.NetResourceScope', 'dsinternals.common.interop.enums.NetResourceType', 'dsinternals.common.interop.enums.NetResourceUsage', 'dsinternals.common.interop.enums.NtStatus', 'dsinternals.common.interop.enums.RegistryKeyRights', 'dsinternals.common.interop.enums.Win32ErrorCode', 'dsinternals.datastore.SystemFlags', 'dsinternals.datastore.enums.AttributeOmSyntax', 'dsinternals.datastore.enums.AttributeSystemFlags', 'dsinternals.datastore.enums.DatabaseState', 'dsinternals.datastore.enums.DomainControllerOptions', 'dsinternals.datastore.enums.FunctionalLevel', 'dsinternals.datastore.enums.LinkType', 'dsinternals.datastore.enums.PekListFlags', 'dsinternals.datastore.enums.PekListVersion', 'dsinternals.datastore.enums.SearchFlags', 'dsinternals.microsoft.database.isam.BoundCriteria', 'dsinternals.microsoft.database.isam.TableType', 'dsinternals.microsoft.database.isam.config.iconfigset', 'dsinternals.microsoft.isam.esent.interop.JET_CP', 'dsinternals.microsoft.isam.esent.interop.JET_DbInfo', 'dsinternals.microsoft.isam.esent.interop.JET_ERRCAT', 'dsinternals.microsoft.isam.esent.interop.JET_ErrorInfo', 'dsinternals.microsoft.isam.esent.interop.JET_EventLoggingLevels', 'dsinternals.microsoft.isam.esent.interop.JET_ExceptionAction', 'dsinternals.microsoft.isam.esent.interop.JET_INDEX_COLUMN', 'dsinternals.microsoft.isam.esent.interop.JET_IOPriority', 'dsinternals.microsoft.isam.esent.interop.JET_IdxInfo', 'dsinternals.microsoft.isam.esent.interop.JET_Move', 'dsinternals.microsoft.isam.esent.interop.JET_SNP', 'dsinternals.microsoft.isam.esent.interop.JET_SNT', 'dsinternals.microsoft.isam.esent.interop.JET_TblInfo', 'dsinternals.microsoft.isam.esent.interop.JET_cbtyp', 'dsinternals.microsoft.isam.esent.interop.JET_coltyp', 'dsinternals.microsoft.isam.esent.interop.JET_dbstate', 'dsinternals.microsoft.isam.esent.interop.JET_err', 'dsinternals.microsoft.isam.esent.interop.JET_filetype', 'dsinternals.microsoft.isam.esent.interop.JET_objtyp', 'dsinternals.microsoft.isam.esent.interop.JET_param', 'dsinternals.microsoft.isam.esent.interop.JET_prep', 'dsinternals.microsoft.isam.esent.interop.JET_sesparam', 'dsinternals.microsoft.isam.esent.interop.JET_wrn', 'dsinternals.microsoft.isam.esent.interop.LegacyFileNames', 'dsinternals.microsoft.isam.esent.interop.ObjectInfoFlags', 'dsinternals.microsoft.isam.esent.interop.ObjectInfoGrbit', 'dsinternals.microsoft.isam.esent.interop.esent.esentstubattributes', 'dsinternals.replication.rpcprotocol', 'dsinternals.sam.interop.enums.LsaPolicyAccessMask', 'dsinternals.sam.interop.enums.LsaPolicyInformationClass', 'dsinternals.sam.interop.enums.SamCommonAccessMask', 'dsinternals.sam.interop.enums.SamDomainAccessMask', 'dsinternals.sam.interop.enums.SamDomainInformationClass', 'dsinternals.sam.interop.enums.SamDomainPasswordProperties', 'dsinternals.sam.interop.enums.SamServerAccessMask', 'dsinternals.sam.interop.enums.SamSidType', 'dsinternals.sam.interop.enums.SamUserAccessMask', 'dsinternals.sam.interop.enums.SamUserInformationClass', 'dsinternals.system.DateTime', 'dsinternals.system.Guid']
IMPORT_CHECK = r"(?<![\w.])(?:dsinternals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DSINTERNALS_HELP = [
    "# dsinternals - مكتبة dsinternals للغة APL",
]

_DSINTERNALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dsinternals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DSINTERNALS_CONSTS:
        return DSINTERNALS_CONSTS[word]
    if word in DSINTERNALS_FUNCS:
        return DSINTERNALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DSINTERNALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DSINTERNALS_TOKEN.sub(_dsinternals_replace, text)
