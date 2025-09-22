from spire.pdf.common import *
from spire.pdf import *

doc = PdfDocument()

doc.LoadFromFile("D:/Trabalho - Assinatura Digital.pdf")

pfxCertificatePath = "D:/certificado.pfx"

pfxPassword = "1234"

signatureMaker = PdfOrdinarySignatureMaker(doc, pfxCertificatePath, pfxPassword)

signatureMaker.MakeSignature("Assinado por João Marcelo")

doc.SaveToFile("D:/PDF - Assinado.pdf")

doc.Dispose()