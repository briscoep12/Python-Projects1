import lmstudio as lms
import cv2


    
model = lms.llm("google/gemma-4-e4b")

if __name__ == "__main__":
    while(True):
        
        UserInput = input("insert file path")
        if UserInput == "quit":
            break
        else:
            result = model.respond(UserInput)
            print(result)



def clipper(UserInput):
    #Grabbing the clip
    clip = cv2.VideoCapture(UserInput)
    FrameWidth = int(clip.get(3))
    FrameHeight = int(clip.get(4))
    fps = clip.get(cv2.CAP_PROP_FPS)

    #Initializing video reader
    fourcc = cv2.VideoWriter.fourcc(*'mp4v')
    output = cv2.VideoWriter('newclip.mp4', fourcc, fps, (FrameWidth, FrameHeight))
    # remember to release resources when done
    clip.release()
    output.release()
    return 'newclip.mp4'
           
